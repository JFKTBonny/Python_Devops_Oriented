# Network and Cloud Automation

Talking to network devices, and managing AWS, Google Cloud, Azure, Terraform and VirtualBox from Python.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install boto3 paramiko requests flask beautifulsoup4 google-cloud-storage google-cloud-compute azure-identity azure-mgmt-compute azure-storage-blob virtualbox
```

You also need: Credentials for the cloud you use, set up through its own tools or environment variables. Never write them in the scripts.

## Before you run anything

**These scripts can cost money.** They create servers, databases and tables, and do not delete them. Use a sandbox account and remove what you create.

- `006` starts and then stops every EC2 instance tagged `Environment=Dev`.
- `004` and `026` only connect to servers already in `~/.ssh/known_hosts`.

## Try it

From this folder:

```sh
python 010_log_message.py "hello"
AMI_ID=ami-example python 009_generate_terraform_hcl.py   # only writes main.tf
```

## Examples

### Network devices and webhooks

- [001_fetch_device_status.py](001_fetch_device_status.py)
- [002_handle_webhook.py](002_handle_webhook.py)
- [003_fetch_network_data.py](003_fetch_network_data.py)
- [004_ssh_network_device.py](004_ssh_network_device.py)
- [005_scrape_network_status.py](005_scrape_network_status.py)

### AWS

EC2, S3, DynamoDB, Lambda and RDS.

- [006_manage_ec2_instances.py](006_manage_ec2_instances.py)
- [013_upload_file_to_s3.py](013_upload_file_to_s3.py)
- [014_dynamodb_dynamic_capacity.py](014_dynamodb_dynamic_capacity.py)
- [015_deploy_lambda_function.py](015_deploy_lambda_function.py)
- [016_create_rds_instance.py](016_create_rds_instance.py)
- [017_create_rds_snapshot.py](017_create_rds_snapshot.py)
- [025_create_ec2_instance.py](025_create_ec2_instance.py)
- [026_execute_command_on_ec2.py](026_execute_command_on_ec2.py)

### Google Cloud

Storage and virtual machines.

- [007_upload_to_gcs.py](007_upload_to_gcs.py)
- [018_create_gcp_instance.py](018_create_gcp_instance.py)
- [019_gcp_storage_upload.py](019_gcp_storage_upload.py)
- [020_gcp_storage_download.py](020_gcp_storage_download.py)
- [021_gcp_set_bucket_lifecycle.py](021_gcp_set_bucket_lifecycle.py)

### Azure

Blob Storage and virtual machines.

- [008_upload_to_azure_blob.py](008_upload_to_azure_blob.py)
- [022_create_azure_vm.py](022_create_azure_vm.py)
- [023_upload_to_azure_blob.py](023_upload_to_azure_blob.py)
- [024_download_from_azure_blob.py](024_download_from_azure_blob.py)

### Terraform

Generating, running and checking configurations.

- [009_generate_terraform_hcl.py](009_generate_terraform_hcl.py)
- [011_terraform_automation.py](011_terraform_automation.py)
- [012_validate_terraform_plan.py](012_validate_terraform_plan.py)

### Logging helper

- [010_log_message.py](010_log_message.py)

### VirtualBox

- [027_create_virtualbox_vm.py](027_create_virtualbox_vm.py)
- [028_attach_virtualbox_hard_disk.py](028_attach_virtualbox_hard_disk.py)
- [029_configure_virtualbox_network_adapter.py](029_configure_virtualbox_network_adapter.py)
- [030_attach_iso_virtualbox.py](030_attach_iso_virtualbox.py)

---

[Back to all topics](../README.md)
