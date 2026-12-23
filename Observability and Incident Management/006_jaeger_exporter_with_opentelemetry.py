# Script: 006_jaeger_exporter_with_opentelemetry.py

from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter

# Jaeger accepts OpenTelemetry's own protocol (OTLP) on port 4318; the separate
# Jaeger exporter was removed from OpenTelemetry
jaeger_exporter = OTLPSpanExporter(endpoint="http://localhost:4318/v1/traces")

# Create a batch span processor and configure it with the Jaeger exporter
span_processor = BatchSpanProcessor(jaeger_exporter)

# Create a tracer provider and register the batch span processor
tracer_provider = TracerProvider()
tracer_provider.add_span_processor(span_processor)

# Register the tracer provider with OpenTelemetry
trace.set_tracer_provider(tracer_provider)

# Create a sample span
with trace.get_tracer(__name__).start_as_current_span("sample-operation"):
    print("Doing some work")

# Send any remaining spans before the program exits
tracer_provider.shutdown()
