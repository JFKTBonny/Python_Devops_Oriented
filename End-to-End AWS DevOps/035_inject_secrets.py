# Script: 035_inject_secrets.py

import json
import os
from importlib import import_module

# import_module is needed because the file name starts with a digit
get_secret = import_module("034_get_secret").get_secret

def inject_secrets():
    """
    Sets DATABASE_PASSWORD for this process and any child processes it starts.
    """
    secret = get_secret("MyDatabasePassword")
    if secret is None:
        raise RuntimeError("Could not read the secret.")
    os.environ["DATABASE_PASSWORD"] = json.loads(secret)["password"]
    print("Secrets injected successfully.")

if __name__ == "__main__":
    inject_secrets()
