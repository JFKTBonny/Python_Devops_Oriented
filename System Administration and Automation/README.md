# System Administration and Automation

Automating common Linux administration tasks.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install paramiko psutil pandas requests
```

You also need: Linux. Several scripts assume Debian or Ubuntu and need `sudo`.

## Before you run anything

**Use a disposable virtual machine.** These scripts change users, firewall rules, network settings, SSH and system packages.

- `010` turns off SSH password logins. It refuses to run unless your user has an SSH key, but test a new login before you close your session.
- `013` deletes a user together with their home directory.
- `001` only connects to servers already in `~/.ssh/known_hosts`; connect once with `ssh` first.

## Try it

From this folder:

```sh
python 009_monitor_cpu_usage.py      # read-only; stop with Ctrl+C
python 016_monitor_disk_usage.py     # read-only
```

## Examples

### Remote commands

- [001_ssh_command_executor.py](001_ssh_command_executor.py)

### Network and firewall

- [002_update_network_interface.py](002_update_network_interface.py)
- [004_manage_iptables_rules.py](004_manage_iptables_rules.py)
- [018_manage_firewall_rules.py](018_manage_firewall_rules.py)

### Services

- [003_manage_system_services.py](003_manage_system_services.py)

### Editing configuration files

Each script makes a backup first.

- [005_update_bashrc.py](005_update_bashrc.py)
- [006_update_mysql_config.py](006_update_mysql_config.py)
- [007_update_ansible_config.py](007_update_ansible_config.py)

### Deploying from Git

- [008_deploy_git_project.py](008_deploy_git_project.py)

### Monitoring CPU and disk

- [009_monitor_cpu_usage.py](009_monitor_cpu_usage.py)
- [015_monitor_high_cpu_usage.py](015_monitor_high_cpu_usage.py)
- [016_monitor_disk_usage.py](016_monitor_disk_usage.py)

### Security and compliance

SSH hardening, HTTPS requests and policy checks.

- [010_secure_server_setup.py](010_secure_server_setup.py)
- [019_secure_data_transmission.py](019_secure_data_transmission.py)
- [024_system_compliance_checks.py](024_system_compliance_checks.py)

### Users and permissions

- [011_create_user.py](011_create_user.py)
- [012_modify_user.py](012_modify_user.py)
- [013_delete_user.py](013_delete_user.py)
- [014_change_file_permissions_and_ownership.py](014_change_file_permissions_and_ownership.py)

### Packages and updates

- [017_update_system_packages.py](017_update_system_packages.py)
- [025_check_and_update_package.py](025_check_and_update_package.py)

### Logs

Parsing log files, with and without pandas.

- [020_parse_and_analyze_logs.py](020_parse_and_analyze_logs.py)
- [021_analyze_log_data_with_pandas.py](021_analyze_log_data_with_pandas.py)

### Backups

- [022_backup_files.py](022_backup_files.py)
- [023_backup_mysql_database.py](023_backup_mysql_database.py)

### Logging in your own code

- [026_divide_with_logging.py](026_divide_with_logging.py)
- [027_calculate_statistics_with_logging.py](027_calculate_statistics_with_logging.py)

---

[Back to all topics](../README.md)
