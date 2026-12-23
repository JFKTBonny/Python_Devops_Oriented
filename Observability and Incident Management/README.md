# Observability and Incident Management

Metrics, logs, traces and dashboards, and a simple incident workflow.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install prometheus-client flask requests pandas matplotlib plotly dash panel streamlit opentelemetry-sdk opentelemetry-exporter-otlp-proto-http opentelemetry-instrumentation-requests
```

You also need: For tracing, Jaeger with OTLP on port 4318.

## Before you run anything

The incident service keeps its data in memory only, and `017` and `018` expect a service on port 8080 that is not included. For monitoring that works end to end, see the [ticket-triage project](../AI%20Foundations/Final%20Project/).

## Try it

From this folder:

```sh
python 012_triage_incident.py
python 002_track_request_latency.py          # metrics on http://localhost:8000
streamlit run 021_streamlit_sample_dashboard.py
```

## Examples

### Prometheus

Scrape settings, alert rules and measuring latency.

- [001_scrape_config_for_python_app.yaml](001_scrape_config_for_python_app.yaml)
- [002_track_request_latency.py](002_track_request_latency.py)
- [007_prometheus_scrape_config.yaml](007_prometheus_scrape_config.yaml)
- [008_prometheus_alert_rules.yaml](008_prometheus_alert_rules.yaml)

### Logging

- [003_logging_request_processing.py](003_logging_request_processing.py)

### Tracing with OpenTelemetry and Jaeger

- [004_opentelemetry_jaeger_integration.py](004_opentelemetry_jaeger_integration.py)
- [005_instrument_requests_with_opentelemetry.py](005_instrument_requests_with_opentelemetry.py)
- [006_jaeger_exporter_with_opentelemetry.py](006_jaeger_exporter_with_opentelemetry.py)

### Incident workflow

Report, prioritize, respond, follow up and learn. `012` uses `010`, and `011` sends a report to `009`.

- [009_flask_incident_reporting.py](009_flask_incident_reporting.py)
- [010_incident_priorities.py](010_incident_priorities.py)
- [011_report_incident_request.py](011_report_incident_request.py)
- [012_triage_incident.py](012_triage_incident.py)
- [013_orchestrate_response.py](013_orchestrate_response.py)
- [014_monitor_incidents.py](014_monitor_incidents.py)
- [015_post_incident_analysis.py](015_post_incident_analysis.py)
- [016_continuous_improvement.py](016_continuous_improvement.py)

### Watching a system

- [017_proactive_system_monitoring.py](017_proactive_system_monitoring.py)
- [018_system_health_monitoring.py](018_system_health_monitoring.py)

### Dashboards

Dash, Panel, Streamlit and Grafana.

- [019_dash_sample_dashboard.py](019_dash_sample_dashboard.py)
- [020_panel_sample_dashboard.py](020_panel_sample_dashboard.py)
- [021_streamlit_sample_dashboard.py](021_streamlit_sample_dashboard.py)
- [022_create_grafana_dashboard.py](022_create_grafana_dashboard.py)

---

[Back to all topics](../README.md)
