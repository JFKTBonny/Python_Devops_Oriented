# Command-Line Applications

Building command-line tools, from a first argument to subcommands and async work.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install click tqdm argcomplete InquirerPy fuzzywuzzy
```

## Before you run anything

Many commands only print what they would do and mark the missing logic with `TODO`.

## Try it

From this folder:

```sh
python 004_git_like_cli.py --help
python 021_click_greeting.py --help
```

## Examples

### Reading arguments with argparse

- [001_greet_user.py](001_greet_user.py)
- [002_argparse_example.py](002_argparse_example.py)
- [003_cli_argparse_example.py](003_cli_argparse_example.py)
- [004_git_like_cli.py](004_git_like_cli.py)
- [005_file_upload_cli.py](005_file_upload_cli.py)
- [006_process_multiple_files.py](006_process_multiple_files.py)
- [007_authentication_cli.py](007_authentication_cli.py)
- [008_custom_action_argparse.py](008_custom_action_argparse.py)
- [009_argument_dependency_check.py](009_argument_dependency_check.py)

### Asking the user for input

Hidden passwords, defaults and interactive menus.

- [010_secure_password_input.py](010_secure_password_input.py)
- [011_default_user_input.py](011_default_user_input.py)
- [014_interactive_prompt.py](014_interactive_prompt.py)

### Richer argparse tools

Subcommands, progress bars, tab completion, suggestions and help text.

- [012_cloud_infra_cli.py](012_cloud_infra_cli.py)
- [013_file_upload_progress.py](013_file_upload_progress.py)
- [015_argparse_autocomplete.py](015_argparse_autocomplete.py)
- [016_fuzzy_command_suggestion.py](016_fuzzy_command_suggestion.py)
- [017_deploy_command_help.py](017_deploy_command_help.py)

### Async commands

- [018_asyncio_fetch_data.py](018_asyncio_fetch_data.py)
- [019_async_click_tasks.py](019_async_click_tasks.py)

### A practical backup tool

- [020_backup_files.py](020_backup_files.py)

### Click

The same ideas with the Click library, plus a custom URL type.

- [021_click_greeting.py](021_click_greeting.py)
- [022_click_database_management.py](022_click_database_management.py)
- [023_custom_url_validator.py](023_custom_url_validator.py)

---

[Back to all topics](../README.md)
