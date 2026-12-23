# Script: 003_update_and_rollback_deployment.py

import time
from kubernetes import client, config

# Load Kubernetes configuration and initialize the AppsV1 API client
config.load_kube_config()
v1 = client.AppsV1Api()

# Deployment and namespace details
deployment_name, namespace = 'my-deployment', 'default'

# Update deployment to a new image
def update_deployment(new_image):
    """
    Updates the deployment to use a new container image.

    Args:
        new_image (str): The new container image to use.

    Returns:
        str: The image that was replaced, for use in a rollback.
    """
    deployment = v1.read_namespaced_deployment(deployment_name, namespace)
    container = deployment.spec.template.spec.containers[0]
    previous_image, container.image = container.image, new_image
    v1.replace_namespaced_deployment(deployment_name, namespace, deployment)
    print(f"Deployment updated to image {new_image}")
    return previous_image

# Check if the rollout finished
def is_deployment_healthy(timeout=120):
    """
    Waits for every replica to run the new version and become available.

    Args:
        timeout (int): Seconds to wait before treating the rollout as failed.

    Returns:
        bool: True if the rollout finished in time, False otherwise.
    """
    deadline = time.time() + timeout
    while time.time() < deadline:
        deployment = v1.read_namespaced_deployment(deployment_name, namespace)
        wanted, status = deployment.spec.replicas, deployment.status
        if (
            (status.observed_generation or 0) >= deployment.metadata.generation
            and (status.updated_replicas or 0) == wanted
            and (status.replicas or 0) == wanted  # No old pods left
            and (status.available_replicas or 0) == wanted
        ):
            print("Deployment is healthy")
            return True
        time.sleep(2)
    print("Deployment is unhealthy")
    return False

# Main script
if __name__ == "__main__":
    new_image = "your-application-image:new-version"  # Replace with the desired new image
    try:
        previous_image = update_deployment(new_image)
        if not is_deployment_healthy():
            # apps/v1 has no rollback call, so deploy the previous image again
            print("Rolling back deployment...")
            update_deployment(previous_image)
    except client.rest.ApiException as e:
        print(f"ApiException: {e}")  # Handle Kubernetes API exceptions
    except KeyboardInterrupt:
        print("Script interrupted")  # Graceful shutdown on keyboard interrupt
