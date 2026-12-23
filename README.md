# Python for DevOps: study repository

Short Python and DevOps examples grouped by topic, plus one project built end
to end: a support-ticket triage API with tests, a container image, a Kubernetes
deployment, Prometheus monitoring and CI.

## Credits

Most of this repository is the companion code to
***Python for DevOps*** by **Varghese Chacko** (BPB Publications, 2025,
ISBN 9789365895391). The original code is at
[bpbpublications/Python-for-DevOps](https://github.com/bpbpublications/Python-for-DevOps)
and is used under the [MIT License](LICENSE).

What I changed or added:

- Reorganized the chapters into topic folders.
- Added [AI Foundations](AI%20Foundations/), including the
  [ticket-triage project](AI%20Foundations/Final%20Project/).
- Added the [library reference](libraries_reference.txt) and the CI workflow.
- Fixed examples that did not parse or could not work, replaced removed library
  APIs, and made the riskier scripts safer to run.

## Start here

The [ticket-triage project](AI%20Foundations/Final%20Project/) is the part that runs end to end. Its
README covers running it locally and on Kubernetes.

## Topics

Each folder has its own README with setup steps, warnings and a list of examples.

| Folder | Contents |
| --- | --- |
| [AI Foundations](AI%20Foundations/) | **My addition.** NumPy, Pandas, ML basics, model APIs, and the ticket-triage project |
| [Python Fundamentals and File Operations](Python%20Fundamentals%20and%20File%20Operations/) | Control flow, functions, files, exceptions, first tests |
| [Text, Data, APIs, and Security](Text%2C%20Data%2C%20APIs%2C%20and%20Security/) | Regex, JSON/XML/CSV/Excel/PDF, HTTP, encryption |
| [Shell and Process Automation](Shell%20and%20Process%20Automation/) | Shell basics, subprocesses, multiprocessing |
| [Command-Line Applications](Command-Line%20Applications/) | argparse, Click, prompts, async commands |
| [Resilient Python Patterns](Resilient%20Python%20Patterns/) | Decorators, retries, fallbacks, cleanup |
| [System Administration and Automation](System%20Administration%20and%20Automation/) | SSH, services, users, firewall, backups |
| [Configuration Management](Configuration%20Management/) | Ansible, Chef and Puppet with Python |
| [Network and Cloud Automation](Network%20and%20Cloud%20Automation/) | Network devices, AWS, GCP, Azure, Terraform |
| [Docker and Containerization](Docker%20and%20Containerization/) | Dockerfiles and Compose files |
| [Kubernetes and Helm](Kubernetes%20and%20Helm/) | Kubernetes Python client and Helm |
| [CI-CD and Testing](CI-CD%20and%20Testing/) | Jenkins, GitLab, GitHub Actions, Jira, tests |
| [Observability and Incident Management](Observability%20and%20Incident%20Management/) | Prometheus, OpenTelemetry, incident response |
| [Serverless Applications](Serverless%20Applications/) | AWS Chalice |
| [Machine Learning Operations](Machine%20Learning%20Operations/) | Kubeflow Pipelines and MLflow |
| [End-to-End AWS DevOps](End-to-End%20AWS%20DevOps/) | IAM, S3, CloudFront, RDS, ECS, monitoring |

## Using the examples

Most examples stand alone and use placeholder names, so install only the
packages an example imports; see the [library reference](libraries_reference.txt).

**Read a script before running it.** Many act as soon as they are run: they can create billable cloud resources or change users, firewall
rules and SSH settings. Use a disposable VM or a sandbox cloud account. The
examples favor brevity over production security.
