# End-to-End AWS DevOps

The pieces of a complete AWS setup: from infrastructure and permissions to deployment, monitoring and scaling.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install boto3 python-dotenv python-terraform requests
```

You also need: An AWS account with credentials set up through `aws configure` or environment variables. Terraform and Docker for some examples.

## Before you run anything

**These scripts can cost money.** They create databases, caches, networks and distributions, and do not delete them. Use a sandbox account, set a budget alert, and remove what you create.

Names, ARNs and IDs are placeholders. Some scripts only define functions; call them with your own values.

## Try it

From this folder:

```sh
aws sts get-caller-identity          # check which account you are using
python 037_generate_prometheus_config.py   # only writes prometheus.yml
```

## Examples

### Infrastructure

- [001_aws_instance_setup.tf](001_aws_instance_setup.tf)
- [002_setup_aws_resources.py](002_setup_aws_resources.py)
- [044_create_vpc.py](044_create_vpc.py)

### Permissions

`006` combines `003` to `005`.

- [003_create_iam_role.py](003_create_iam_role.py)
- [004_attach_policy_to_role.py](004_attach_policy_to_role.py)
- [005_attach_inline_policy.py](005_attach_inline_policy.py)
- [006_main_iam_role_setup.py](006_main_iam_role_setup.py)

### Local development

Compose, a Dockerfile and setup scripts.

- [009_docker_compose.yml](009_docker_compose.yml)
- [010_python_app_dockerfile](010_python_app_dockerfile)
- [012_automate_local_setup.py](012_automate_local_setup.py)
- [013_stop_docker_compose.py](013_stop_docker_compose.py)
- [014_setup_django_environment.py](014_setup_django_environment.py)
- [015_build_docker_image.py](015_build_docker_image.py)

### Deploying applications

Elastic Beanstalk and ECS.

- [016_deploy_to_elastic_beanstalk.py](016_deploy_to_elastic_beanstalk.py)
- [017_deploy_to_ecs.py](017_deploy_to_ecs.py)
- [030_deploy_to_aws.py](030_deploy_to_aws.py)
- [032_aws_deploy.py](032_aws_deploy.py)

### Frontend hosting

S3 and CloudFront.

- [018_create_s3_bucket.py](018_create_s3_bucket.py)
- [019_upload_files_to_s3.py](019_upload_files_to_s3.py)
- [020_create_cloudfront_distribution.py](020_create_cloudfront_distribution.py)
- [021_invalidate_cache.py](021_invalidate_cache.py)
- [022_build_and_dockerize_react_app.py](022_build_and_dockerize_react_app.py)
- [023_upload_react_app_to_s3.py](023_upload_react_app_to_s3.py)
- [024_setup_cloudfront.py](024_setup_cloudfront.py)

### Databases and cache

RDS and Redis.

- [025_create_rds_instance.py](025_create_rds_instance.py)
- [026_configure_rds_backup_and_monitoring.py](026_configure_rds_backup_and_monitoring.py)
- [027_create_redis_cluster.py](027_create_redis_cluster.py)
- [028_modify_redis_cluster.py](028_modify_redis_cluster.py)

### Pipelines

- [029_ci_cd_pipeline.yml](029_ci_cd_pipeline.yml)
- [031_jenkins_pipeline.groovy](031_jenkins_pipeline.groovy)
- [048_end_to_end_automation_pipeline.yml](048_end_to_end_automation_pipeline.yml)

### Secrets

`035` uses `034`.

- [033_store_secret.py](033_store_secret.py)
- [034_get_secret.py](034_get_secret.py)
- [035_inject_secrets.py](035_inject_secrets.py)

### Monitoring

CloudWatch, Prometheus and Grafana.

- [036_setup_cloudwatch_alarm.py](036_setup_cloudwatch_alarm.py)
- [037_generate_prometheus_config.py](037_generate_prometheus_config.py)
- [038_setup_log_group_and_stream.py](038_setup_log_group_and_stream.py)
- [039_create_log_metric_filter.py](039_create_log_metric_filter.py)
- [040_create_dashboard.py](040_create_dashboard.py)
- [041_create_grafana_dashboard.py](041_create_grafana_dashboard.py)

### Certificates, network security and compliance

- [042_create_and_associate_certificate.py](042_create_and_associate_certificate.py)
- [043_create_and_manage_security_group.py](043_create_and_manage_security_group.py)
- [045_check_compliance.py](045_check_compliance.py)

### Snapshots

- [046_create_ec2_snapshot.py](046_create_ec2_snapshot.py)
- [047_create_rds_snapshot.py](047_create_rds_snapshot.py)

### Updating and scaling

- [049_perform_rolling_update.py](049_perform_rolling_update.py)
- [050_scale_ec2_instances.py](050_scale_ec2_instances.py)
- [051_scale_ecs_service.py](051_scale_ecs_service.py)

---

[Back to all topics](../README.md)
