# Script: 009_mlflow_logging_example.py

import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, log_loss
from sklearn.model_selection import train_test_split

def train_and_log(num_trees, max_depth):
    """
    Trains a small model and records its parameters, metrics and files in MLflow.
    """
    X, y = load_iris(return_X_y=True)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

    with mlflow.start_run():
        # Log parameters (key-value pairs)
        mlflow.log_param('num_trees', num_trees)
        mlflow.log_param('max_depth', max_depth)

        model = RandomForestClassifier(n_estimators=num_trees, max_depth=max_depth, random_state=42)
        model.fit(X_train, y_train)

        # Log metrics (key-value pairs)
        mlflow.log_metric('accuracy', accuracy_score(y_test, model.predict(X_test)))
        mlflow.log_metric('loss', log_loss(y_test, model.predict_proba(X_test)))

        # Log the model itself
        # MLflow asks you to approve tree types explicitly; this is safe here
        # because the model was trained just above, not downloaded
        mlflow.sklearn.log_model(
            model,
            name="my_model",
            skops_trusted_types=["sklearn.tree._tree.Tree"]
        )

if __name__ == "__main__":
    # Set or create an experiment in MLflow
    mlflow.set_experiment('my_experiment')
    train_and_log(num_trees=100, max_depth=5)
