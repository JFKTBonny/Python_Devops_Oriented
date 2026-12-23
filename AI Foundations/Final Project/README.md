# Final Project: AI Support-Ticket Triage Service

Build and deploy a service that analyzes support tickets using a public or
synthetic dataset. Combine the skills from the other AI Foundations folders
with the DevOps practices in this repository.

## Project milestones

1. Use NumPy and Pandas to inspect, clean, and prepare ticket data.
2. Establish a statistical baseline and train and evaluate a simple classifier.
3. Integrate a model API or framework to summarize tickets or suggest a
   category, and compare its output with the baseline.
4. Expose the workflow through a tested Python API; validate inputs and handle
   model failures explicitly.
5. Containerize the service, add CI checks, and deploy it using an appropriate
   cloud platform.
6. Monitor latency, errors, model usage, and prediction quality.

Use synthetic or public data; do not include real customer information or API
credentials in the project.

## Run locally

From this directory, install the shared dependencies and train the model:

```sh
python -m pip install -r ../requirements-dev.txt
python train_model.py
uvicorn app:app --reload
```

Send a ticket to `POST /triage` as JSON, for example:

```json
{"text": "I was charged twice for my monthly subscription"}
```

Run the API tests after training with `python -m pytest`. Build the container
from this directory with `docker build -f Dockerfile -t ticket-triage ..`;
the image installs runtime dependencies and trains the bundled sample model.
The tiny synthetic dataset is for learning and does not indicate real-world
model performance.

## Endpoints

| Endpoint | Purpose |
| --- | --- |
| `POST /triage` | Predict a ticket's category |
| `GET /health` | Process is alive |
| `GET /ready` | Model is loaded; returns 503 otherwise |
| `GET /metrics` | Prometheus metrics |

## Run on Kubernetes

This needs Docker, [kind](https://kind.sigs.k8s.io/) and `kubectl`. From this
directory:

```sh
docker build -f Dockerfile -t ticket-triage:local ..
kind create cluster --name triage
kind load docker-image ticket-triage:local --name triage
kubectl apply -k deploy
./deploy/smoke_test.sh
```

The smoke test requests a prediction and checks that Prometheus recorded it.
To browse the metrics and alerts, run
`kubectl -n ticket-triage port-forward service/prometheus 9090` and open
<http://localhost:9090>. Remove everything with
`kind delete cluster --name triage`.

## Monitoring

`deploy/alerts.yml` covers the service being down, a high error rate, slow
requests, and low prediction confidence. Test the rules with
`promtool test rules alerts_test.yml` from `deploy/`. Alerts are only visible in
Prometheus; sending notifications would need Alertmanager. Confidence is not
accuracy: measuring real quality needs tickets labelled by people.

## CI

`.github/workflows/ci.yml` checks syntax, runs the tests, builds the image, and
runs the smoke test on a temporary kind cluster. It does not deploy to a cloud.

## Not done yet

Milestone 3's comparison with a model API, and deployment to a cloud platform.
