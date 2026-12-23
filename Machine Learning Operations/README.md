# Machine Learning Operations

Training models, tracking experiments and running machine-learning pipelines.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install scikit-learn pandas joblib kfp mlflow
```

You also need: A Kubeflow installation, only to run the compiled pipelines.

## Before you run anything

`004` expects an `input_data.csv` with a `label` column. The image names in the pipelines are placeholders. New to machine learning? Start with [AI Foundations](../AI%20Foundations/).

## Try it

From this folder:

```sh
python 001_knn_classifier_accuracy.py
python 009_mlflow_logging_example.py
```

## Examples

### Training

A first classifier, then a prepare-and-train pair: `005` reads the file `004` writes.

- [001_knn_classifier_accuracy.py](001_knn_classifier_accuracy.py)
- [004_preprocess_data.py](004_preprocess_data.py)
- [005_train_random_forest.py](005_train_random_forest.py)

### Container images

Base images for the pipeline steps.

- [006_dockerfile_python_ml](006_dockerfile_python_ml)
- [007_dockerfile_python_base](007_dockerfile_python_base)

### Kubeflow Pipelines

Both compile to a YAML file that you upload to Kubeflow.

- [002_kfp_sample_pipeline.py](002_kfp_sample_pipeline.py)
- [008_kfp_ml_pipeline.py](008_kfp_ml_pipeline.py)

### MLflow

Tracking a run, and describing a project and its environment.

- [009_mlflow_logging_example.py](009_mlflow_logging_example.py)
- [010_mlproject_file.yaml](010_mlproject_file.yaml)
- [011_conda_environment.yaml](011_conda_environment.yaml)

---

[Back to all topics](../README.md)
