import time
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException, Request, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest
from pydantic import BaseModel, Field


MODEL_PATH = Path(__file__).resolve().parent / ".artifacts" / "ticket_classifier.joblib"
app = FastAPI(title="Support Ticket Triage")
model = None

REQUESTS = Counter(
    "triage_http_requests_total", "HTTP requests", ["method", "path", "status"]
)
LATENCY = Histogram(
    "triage_http_request_duration_seconds", "HTTP request latency", ["path"]
)
PREDICTIONS = Counter(
    "triage_predictions_total", "Predictions by category", ["category"]
)
CONFIDENCE = Histogram(
    "triage_prediction_confidence",
    "Confidence of the chosen category",
    buckets=[0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
)


class TicketRequest(BaseModel):
    text: str = Field(min_length=5, max_length=5000)


def load_model():
    global model
    if model is None and MODEL_PATH.exists():
        model = joblib.load(MODEL_PATH)
    return model


@app.middleware("http")
async def record_metrics(request: Request, call_next):
    start = time.perf_counter()
    status = 500  # Reported when the handler raises
    try:
        response = await call_next(request)
        status = response.status_code
        return response
    finally:
        # Use the route template so unknown URLs cannot create endless series.
        path = getattr(request.scope.get("route"), "path", "unmatched")
        REQUESTS.labels(request.method, path, status).inc()
        LATENCY.labels(path).observe(time.perf_counter() - start)


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.get("/ready")
def ready():
    if load_model() is None:
        raise HTTPException(status_code=503, detail="Model is not loaded.")
    return {"status": "ready"}


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": load_model() is not None}


@app.post("/triage")
def triage(ticket: TicketRequest):
    classifier = load_model()
    if classifier is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not trained. Run `python train_model.py` first.",
        )

    probabilities = classifier.predict_proba([ticket.text])[0]
    best_index = probabilities.argmax()
    category = str(classifier.classes_[best_index])
    confidence = float(probabilities[best_index])
    PREDICTIONS.labels(category).inc()
    CONFIDENCE.observe(confidence)
    return {"category": category, "confidence": confidence}
