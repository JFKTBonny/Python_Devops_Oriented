# CI-CD and Testing

Pipelines for Jenkins, GitLab and GitHub Actions, Jira automation, and several styles of testing.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install pytest requests pyyaml jira paramiko selenium behave
```

You also need: Depending on the example: Jenkins, GitLab, a Jira account, or Chrome for `021`.

## Before you run anything

`003` deploys to your current Kubernetes cluster and the Jira scripts change real issues. Most URLs and names are placeholders.

This repository's own working pipeline is [.github/workflows/ci.yml](../.github/workflows/ci.yml).

## Try it

From this folder:

```sh
python 006_generate_dynamic_pipeline.py
python -m pytest 025_test_mock_api.py
```

## Examples

### Jenkins

Including a Python script that generates pipelines.

- [001_generate_pipeline.py](001_generate_pipeline.py)
- [002_deploy_to_staging.groovy](002_deploy_to_staging.groovy)
- [004_build_and_push_image.groovy](004_build_and_push_image.groovy)

### GitLab CI

- [005_gitlab_ci.yml](005_gitlab_ci.yml)
- [006_generate_dynamic_pipeline.py](006_generate_dynamic_pipeline.py)
- [007_generate_pipeline_stages.py](007_generate_pipeline_stages.py)
- [008_generate_gitlab_api_pipeline.py](008_generate_gitlab_api_pipeline.py)
- [009_generate_python_pipeline_tasks.py](009_generate_python_pipeline_tasks.py)
- [028_gitlab_ci_deploy_k8s.yaml](028_gitlab_ci_deploy_k8s.yaml)

### GitHub Actions

Python scripts that generate workflows.

- [010_generate_github_actions_pipeline.py](010_generate_github_actions_pipeline.py)
- [011_generate_parameterized_workflow.py](011_generate_parameterized_workflow.py)
- [012_deploy_to_aws.py](012_deploy_to_aws.py)
- [013_generate_conditional_workflow.py](013_generate_conditional_workflow.py)
- [014_custom_action_workflow.py](014_custom_action_workflow.py)

### Jira

Update, create, comment on and link issues from a pipeline.

- [015_jira_integration.py](015_jira_integration.py)
- [016_create_and_manage_jira_issue.py](016_create_and_manage_jira_issue.py)
- [017_add_comment_to_jira_issue.py](017_add_comment_to_jira_issue.py)
- [018_add_link_to_jira_issue.py](018_add_link_to_jira_issue.py)

### Build and deploy

With kubectl, make or SSH.

- [003_deploy.py](003_deploy.py)
- [019_build_project.py](019_build_project.py)
- [020_deploy_to_server.py](020_deploy_to_server.py)

### Tests

Browser, unit, API, behavior-driven and mocked tests.

- [021_test_login.py](021_test_login.py)
- [022_test_math_operations.py](022_test_math_operations.py)
- [023_test_api_requests.py](023_test_api_requests.py)
- [024_test_login_behave.py](024_test_login_behave.py)
- [025_test_mock_api.py](025_test_mock_api.py)

### Container and Kubernetes files

- [026_dockerfile_microservice.Dockerfile](026_dockerfile_microservice.Dockerfile)
- [027_kubernetes_deployment_manifest.yaml](027_kubernetes_deployment_manifest.yaml)

---

[Back to all topics](../README.md)
