# Resilient Python Patterns

Small patterns that keep programs working, or failing cleanly, when something goes wrong.

## Before you run anything

`008` reads a `data.txt` file that you need to create.

## Try it

From this folder:

```sh
python 005_retry_with_backoff.py
```

## Examples

### Decorators

Adding logging, access checks and timing around a function.

- [001_log_decorator_example.py](001_log_decorator_example.py)
- [002_authenticate_decorator.py](002_authenticate_decorator.py)
- [003_timer_decorator.py](003_timer_decorator.py)

### Structured error handling

`try`, `except`, `else` and `finally`.

- [004_exception_handling_structure.py](004_exception_handling_structure.py)

### Retries and fallbacks

Exponential backoff and a second data source.

- [005_retry_with_backoff.py](005_retry_with_backoff.py)
- [006_data_fetch_with_fallback.py](006_data_fetch_with_fallback.py)

### Failing loudly

Log, alert, then raise again.

- [007_transaction_processing_with_logging.py](007_transaction_processing_with_logging.py)

### Cleaning up

Always closing a file.

- [008_file_handling_with_finally.py](008_file_handling_with_finally.py)

---

[Back to all topics](../README.md)
