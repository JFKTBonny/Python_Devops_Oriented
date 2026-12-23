# Script: 025_check_and_update_package.py

import json
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version
from urllib.request import urlopen

def pip_install(*arguments):
    """
    Runs pip for the current Python interpreter.
    """
    subprocess.run([sys.executable, "-m", "pip", "install", *arguments], check=True)

def check_and_update_package(package_name):
    """
    Checks the installed version of a package and updates it if a newer version is available.
    :param package_name: Name of the package to check and update.
    """
    try:
        current_version = version(package_name)
    except PackageNotFoundError:
        print(f"Package '{package_name}' is not installed. Installing...")
        pip_install(package_name)
        return

    # Get the latest available version of the package from PyPI
    with urlopen(f"https://pypi.org/pypi/{package_name}/json", timeout=10) as response:
        latest_version = json.load(response)["info"]["version"]

    if current_version != latest_version:
        print(f"Updating {package_name} from {current_version} to {latest_version}")
        pip_install("--upgrade", package_name)
    else:
        print(f"{package_name} is up-to-date. Current version: {current_version}")

if __name__ == "__main__":
    # Example usage
    try:
        check_and_update_package('requests')  # Replace 'requests' with the package you want to check and update
    except (subprocess.CalledProcessError, OSError) as e:
        print(f"Could not check or update the package: {e}")
