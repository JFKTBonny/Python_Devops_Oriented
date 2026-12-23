# Serverless Applications

A minimal serverless API on AWS using [Chalice](https://aws.github.io/chalice/).

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install chalice
```

You also need: An AWS account, only if you deploy.

## Before you run anything

`chalice deploy` creates real AWS resources. Remove them with `chalice delete`.

## Try it

From this folder:

```sh
chalice new-project hello-chalice
cp 001_hello_chalice.py hello-chalice/app.py
cd hello-chalice && chalice local   # http://localhost:8000
```

## Examples

### Hello world

One route that returns JSON.

- [001_hello_chalice.py](001_hello_chalice.py)

---

[Back to all topics](../README.md)
