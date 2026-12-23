# Kubernetes and Helm

Managing Kubernetes with its Python client, and Helm through its command line.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install kubernetes
```

You also need: A cluster, `kubectl`, and Helm 3 or later for `006` to `008`. [kind](https://kind.sigs.k8s.io/) gives you a free local cluster.

## Before you run anything

The scripts act on whichever cluster `kubectl config current-context` shows, so check it first. `009` uses a sample password and keeps no data after a restart; it is not suitable for production.

## Try it

From this folder:

```sh
kind create cluster --name practice
python 001_kubernetes_pod_management.py
kind delete cluster --name practice
```

## Examples

### Pods

Create, watch and delete.

- [001_kubernetes_pod_management.py](001_kubernetes_pod_management.py)

### Deployments

Create, scale, update and roll back.

- [002_dynamic_scaling_deployment.py](002_dynamic_scaling_deployment.py)
- [003_update_and_rollback_deployment.py](003_update_and_rollback_deployment.py)
- [004_create_nginx_deployment.py](004_create_nginx_deployment.py)
- [005_scale_deployment.py](005_scale_deployment.py)

### Helm

Install, upgrade, list and remove releases, with custom values.

- [006_manage_helm_charts.py](006_manage_helm_charts.py)
- [007_manage_helm_releases.py](007_manage_helm_releases.py)
- [008_deploy_with_custom_values.py](008_deploy_with_custom_values.py)

### A database on Kubernetes

- [009_deploy_postgresql_database.py](009_deploy_postgresql_database.py)

---

[Back to all topics](../README.md)
