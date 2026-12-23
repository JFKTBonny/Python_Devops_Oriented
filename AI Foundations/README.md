# AI Foundations

A short path from data basics to a deployed AI service. Most examples
use the theme of support tickets, which leads up to the final project.

## Learning path

1. [NumPy and Pandas](NumPy%20and%20Pandas/): load, inspect and summarize data.
2. [Statistics and Machine Learning](Statistics%20and%20Machine%20Learning/):
   set a baseline and read classification metrics.
3. [Model APIs and Frameworks](Model%20APIs%20and%20Frameworks/): call a hosted
   model safely.
4. [Final Project](Final%20Project/): train a ticket classifier and serve it as
   an API with tests, a container, Kubernetes and monitoring.

## Setup

From this folder:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

`requirements.txt` holds what the examples and the API need;
`requirements-dev.txt` adds the test tools. The model API example uses only the
standard library, but needs an API key.

---

[Back to all topics](../README.md)
