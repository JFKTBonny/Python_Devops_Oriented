# Configuration Management

Using Python alongside Ansible, Chef and Puppet, and sharing configuration between services.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install ansible pyyaml requests etcd3
```

You also need: The tool each example targets: Ansible, Chef, Puppet, Consul or etcd.

## Before you run anything

Most files are fragments that belong inside a larger project, and contain placeholder paths.

## Try it

From this folder:

```sh
python 019_apply_configuration.py
ansible-playbook --syntax-check 001_ensure_apache_installed_running.yml
```

## Examples

### Ansible

Playbooks, a custom Python module and a role.

- [001_ensure_apache_installed_running.yml](001_ensure_apache_installed_running.yml)
- [002_check_file_existence.py](002_check_file_existence.py)
- [003_check_file_existence_playbook.yml](003_check_file_existence_playbook.yml)
- [004_apply_custom_role.yml](004_apply_custom_role.yml)

### Chef

Running Python from a recipe or custom resource.

- [005_execute_python_script.rb](005_execute_python_script.rb)
- [006_inline_python_code.rb](006_inline_python_code.rb)
- [011_deploy_application.rb](011_deploy_application.rb)

### Puppet

Running Python, generating Hiera data and custom facts, and a custom provider.

- [007_run_python_script.pp](007_run_python_script.pp)
- [008_generate_hiera_config.py](008_generate_hiera_config.py)
- [009_generate_custom_fact.py](009_generate_custom_fact.py)
- [010_cloud_service_provider.rb](010_cloud_service_provider.rb)

### Back up, check and roll back

Ansible task snippets meant to be used together in one playbook.

- [012_backup_configuration.yml](012_backup_configuration.yml)
- [013_check_application_health.yml](013_check_application_health.yml)
- [014_revert_configuration_on_healthcheck_failure.yml](014_revert_configuration_on_healthcheck_failure.yml)

### Compliance

A security-header check and a workflow that runs it.

- [015_check_security_headers.py](015_check_security_headers.py)
- [016_compliance_check_workflow.yml](016_compliance_check_workflow.yml)

### Shared configuration

Reading from Consul, watching etcd and applying changes.

- [017_fetch_config_from_consul.py](017_fetch_config_from_consul.py)
- [018_watch_config_changes_etcd.py](018_watch_config_changes_etcd.py)
- [019_apply_configuration.py](019_apply_configuration.py)

---

[Back to all topics](../README.md)
