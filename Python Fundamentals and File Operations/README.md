# Python Fundamentals and File Operations

The Python basics that the other folders build on. Start here if you are new to Python.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install requests pytest
```

## Before you run anything

The file examples create, move and delete files in the current directory, so run them from an empty folder.

## Try it

From this folder:

```sh
python 001_simple_if_else.py
python 039_unit_tests_math_operations.py
python -m pytest 040_test_add_pytest.py
```

## Examples

### Control flow and functions

Conditions, loops and writing functions.

- [001_simple_if_else.py](001_simple_if_else.py)
- [002_for_loop_print_numbers.py](002_for_loop_print_numbers.py)
- [003_while_loop_counter.py](003_while_loop_counter.py)
- [004_for_loop_with_break.py](004_for_loop_with_break.py)
- [005_for_loop_with_continue.py](005_for_loop_with_continue.py)
- [006_function_greet.py](006_function_greet.py)
- [007_function_add_numbers.py](007_function_add_numbers.py)

### Modules

Importing your own code and the standard library.

- [008_import_math_operations.py](008_import_math_operations.py)
- [009_import_specific_function.py](009_import_specific_function.py)
- [010_math_module_sqrt.py](010_math_module_sqrt.py)
- [math_operations.py](math_operations.py)

### Reading and writing files

- [011_file_read_content.py](011_file_read_content.py)
- [012_file_read_lines.py](012_file_read_lines.py)
- [013_file_write_example.py](013_file_write_example.py)
- [014_file_append_example.py](014_file_append_example.py)
- [015_file_read_with.py](015_file_read_with.py)

### Managing files and folders

Rename, move, delete, inspect and create.

- [016_file_rename.py](016_file_rename.py)
- [017_file_remove.py](017_file_remove.py)
- [018_check_file_exists.py](018_check_file_exists.py)
- [019_get_file_size.py](019_get_file_size.py)
- [020_get_file_modification_time.py](020_get_file_modification_time.py)
- [021_move_file.py](021_move_file.py)
- [022_file_permissions.py](022_file_permissions.py)
- [023_create_directory.py](023_create_directory.py)
- [024_change_directory.py](024_change_directory.py)
- [025_delete_directory.py](025_delete_directory.py)
- [026_list_directory_contents.py](026_list_directory_contents.py)

### Errors and exceptions

Handling failures and raising your own exceptions.

- [027_exception_handling_division.py](027_exception_handling_division.py)
- [028_multiple_exception_handling_with_examples.py](028_multiple_exception_handling_with_examples.py)
- [029_try_except_else_finally.py](029_try_except_else_finally.py)
- [030_raise_custom_exception.py](030_raise_custom_exception.py)
- [031_custom_exception_negative_age.py](031_custom_exception_negative_age.py)

### Small automation tasks

Environment variables, tidying folders, backups, ping, email and HTTP calls.

- [032_get_environment_variable.py](032_get_environment_variable.py)
- [033_organize_files_by_extension.py](033_organize_files_by_extension.py)
- [034_backup_folder.py](034_backup_folder.py)
- [035_ping_servers.py](035_ping_servers.py)
- [036_send_email_smtp.py](036_send_email_smtp.py)
- [037_api_get_request.py](037_api_get_request.py)
- [038_api_get_with_auth.py](038_api_get_with_auth.py)

### First tests

The same idea in `unittest` and `pytest`.

- [039_unit_tests_math_operations.py](039_unit_tests_math_operations.py)
- [040_test_add_pytest.py](040_test_add_pytest.py)

---

[Back to all topics](../README.md)
