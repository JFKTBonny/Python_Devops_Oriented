# Docker and Containerization

Dockerfiles and Compose files for typical Python applications.

## Setup

You also need: Docker with the Compose plugin.

## Before you run anything

These are templates: they expect your own application code or images such as `my-flask-app`. The database passwords are samples, so change them.

## Try it

From this folder:

```sh
docker compose -f 003_docker_compose_flask_postgres.yml config   # check a file
docker compose -f 005_docker_compose_jupyter_notebook.yml up     # uses a public image
```

## Examples

### Dockerfiles

A simple image and a multi-stage build.

- [002_dockerfile_python_app.Dockerfile](002_dockerfile_python_app.Dockerfile)
- [009_multi_stage_dockerfile_python.Dockerfile](009_multi_stage_dockerfile_python.Dockerfile)

### Multi-service Compose files

Flask with PostgreSQL, Django with Redis, Jupyter, a full stack and a Celery worker.

- [003_docker_compose_flask_postgres.yml](003_docker_compose_flask_postgres.yml)
- [004_docker_compose_django_redis.yml](004_docker_compose_django_redis.yml)
- [005_docker_compose_jupyter_notebook.yml](005_docker_compose_jupyter_notebook.yml)
- [006_docker_compose_full_stack_app.yml](006_docker_compose_full_stack_app.yml)
- [007_docker_compose_celery_worker.yml](007_docker_compose_celery_worker.yml)

### Compose features

Volumes, health checks and resource limits.

- [008_docker_compose_app_with_volume.yml](008_docker_compose_app_with_volume.yml)
- [010_docker_compose_with_healthcheck.yml](010_docker_compose_with_healthcheck.yml)
- [011_docker_compose_with_resource_limits.yml](011_docker_compose_with_resource_limits.yml)

---

[Back to all topics](../README.md)
