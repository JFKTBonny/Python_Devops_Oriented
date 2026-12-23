# Script: 007_manage_helm_releases.py

import json
import subprocess

# Helm 3 removed the Tiller server that PyHelm talked to, so this uses the helm CLI.

def install_from_repo(release_name, chart_name, repo_url, namespace="default", dry_run=False):
    """
    Installs a chart from a repository, or upgrades it if it is already installed.
    """
    command = [
        "helm", "upgrade", "--install", release_name, chart_name,
        "--repo", repo_url, "--namespace", namespace
    ]
    if dry_run:
        command.append("--dry-run")
    subprocess.run(command, check=True)
    print(f"Release '{release_name}' installed in the '{namespace}' namespace.")

def list_releases():
    """
    Returns the releases in all namespaces as a list of dictionaries.
    """
    result = subprocess.run(
        ["helm", "list", "--all-namespaces", "--output", "json"],
        check=True, capture_output=True, text=True
    )
    return json.loads(result.stdout)

if __name__ == "__main__":
    # Replace with your release, chart and repository
    install_from_repo("my-release", "my-chart", "https://example.com/charts")
    print("Current Helm releases:")
    for release in list_releases():
        print(f"Name: {release['name']}, Namespace: {release['namespace']}, Status: {release['status']}")
