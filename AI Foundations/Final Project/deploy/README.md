# Deployment files

Runs the ticket-triage API and Prometheus on Kubernetes, in their own
`ticket-triage` namespace. The [project README](../README.md) has the full steps.

| File | Purpose |
| --- | --- |
| [kustomization.yaml](kustomization.yaml) | Entry point; `kubectl apply -k .` applies everything |
| [namespace.yaml](namespace.yaml) | The `ticket-triage` namespace |
| [app.yaml](app.yaml) | The API: two replicas, health checks and services |
| [prometheus.yaml](prometheus.yaml) | Prometheus; its data is lost when the pod restarts |
| [prometheus.yml](prometheus.yml) | What Prometheus scrapes |
| [alerts.yml](alerts.yml) | Alert rules |
| [alerts_test.yml](alerts_test.yml) | Tests for the alert rules |
| [smoke_test.sh](smoke_test.sh) | Checks a running deployment end to end |

`prometheus.yaml` deploys Prometheus; `prometheus.yml` configures it.

## Checks

From this folder:

```sh
kubectl kustomize .                   # show the generated manifests
promtool check config prometheus.yml
promtool test rules alerts_test.yml
./smoke_test.sh                       # needs the deployment to be running
```

The image name `ticket-triage:local` works with kind after
`kind load docker-image`. For a shared cluster, push the image to a registry and
change the name in `app.yaml`.
