# Script: 002_setup_aws_resources.py

from python_terraform import Terraform

def setup_aws_resources():
    """
    Sets up AWS resources using Terraform.
    """
    # Terraform reads AWS credentials from your environment or ~/.aws; never put them in code

    # Initialize Terraform in the specified working directory
    tf = Terraform(working_dir="./terraform")
    tf.init()  # Initialize Terraform configurations

    # Plan Terraform execution
    print("Planning infrastructure...")
    tf.plan()  # Generate and show the execution plan

    # Apply the Terraform plan to create/update resources
    print("Applying configuration...")
    tf.apply(skip_plan=True)  # Apply the changes without prompting for confirmation

    print("AWS resources have been successfully set up.")

if __name__ == "__main__":
    setup_aws_resources()
