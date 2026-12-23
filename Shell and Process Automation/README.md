# Shell and Process Automation

Combining the shell with Python, and starting, watching and stopping processes.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install psutil requests schedule
```

You also need: Linux or macOS for the shell examples; Linux with systemd for `042`.

## Before you run anything

`042` starts and then stops Apache using `sudo`. `003` includes `chmod 777` to show the notation; avoid it on real files.

## Try it

From this folder:

```sh
python 026_multiprocessing_example.py
echo "data" | python receive_input.py
```

## Examples

### Shell basics

Command references for files and permissions; read them rather than running them as scripts.

- [001_file_directory_operations.sh](001_file_directory_operations.sh)
- [002_file_permission_operations.sh](002_file_permission_operations.sh)
- [003_numeric_chmod_operations.sh](003_numeric_chmod_operations.sh)

### Files from Python

- [004_change_working_directory.py](004_change_working_directory.py)
- [005_list_files_directory.py](005_list_files_directory.py)
- [006_copy_file.py](006_copy_file.py)
- [007_create_directory.py](007_create_directory.py)
- [008_remove_file.py](008_remove_file.py)
- [009_search_pattern_in_file.py](009_search_pattern_in_file.py)

### Running commands and gathering system information

- [010_run_command_and_write_output.py](010_run_command_and_write_output.py)
- [011_execute_multiple_commands.py](011_execute_multiple_commands.py)
- [012_disk_and_system_info.py](012_disk_and_system_info.py)

### Everyday tasks

Email, archives, downloads, JSON and CSV.

- [013_send_email_smtp.py](013_send_email_smtp.py)
- [014_create_compressed_archive.py](014_create_compressed_archive.py)
- [015_download_file.py](015_download_file.py)
- [016_read_json_file.py](016_read_json_file.py)
- [017_read_csv_file.py](017_read_csv_file.py)

### Mixing shell and Python

Calling one from the other and passing data between them. The unnumbered files are helpers for these examples.

- [018_execute_and_capture_shell_commands.py](018_execute_and_capture_shell_commands.py)
- [019_run_python_script_from_bash.sh](019_run_python_script_from_bash.sh)
- [020_bash_python_piping.sh](020_bash_python_piping.sh)
- [021_embed_python_in_bash.sh](021_embed_python_in_bash.sh)
- [022_manage_environment_variables.py](022_manage_environment_variables.py)
- [023_run_python_and_upload.sh](023_run_python_and_upload.sh)
- [generate_output.py](generate_output.py)
- [process_data.py](process_data.py)
- [receive_input.py](receive_input.py)
- [upload_script.sh](upload_script.sh)

### Subprocesses

- [024_run_subprocess_commands.py](024_run_subprocess_commands.py)
- [025_pipe_commands_with_subprocess.py](025_pipe_commands_with_subprocess.py)

### Multiprocessing

Pools, queues, pipes and locks.

- [026_multiprocessing_example.py](026_multiprocessing_example.py)
- [027_multiprocessing_with_pool.py](027_multiprocessing_with_pool.py)
- [028_multiprocessing_with_queue.py](028_multiprocessing_with_queue.py)
- [029_multiprocessing_with_pipe.py](029_multiprocessing_with_pipe.py)
- [030_multiprocessing_with_lock.py](030_multiprocessing_with_lock.py)

### Monitoring and restarting processes

- [031_psutil_process_monitoring.py](031_psutil_process_monitoring.py)
- [032_subprocess_start_and_terminate.py](032_subprocess_start_and_terminate.py)
- [033_subprocess_auto_restart.py](033_subprocess_auto_restart.py)
- [034_schedule_process_monitoring.py](034_schedule_process_monitoring.py)
- [035_send_email_alert.py](035_send_email_alert.py)

### Capturing output and exit codes

- [036_run_command_and_capture_output.py](036_run_command_and_capture_output.py)
- [038_subprocess_run_capture_output.py](038_subprocess_run_capture_output.py)
- [039_check_process_status.py](039_check_process_status.py)
- [040_subprocess_capture_output_and_error.py](040_subprocess_capture_output_and_error.py)
- [041_wait_for_process_and_get_return_code.py](041_wait_for_process_and_get_return_code.py)

### Forking and systemd

Linux only.

- [037_fork_process.py](037_fork_process.py)
- [042_manage_systemd_service.py](042_manage_systemd_service.py)

---

[Back to all topics](../README.md)
