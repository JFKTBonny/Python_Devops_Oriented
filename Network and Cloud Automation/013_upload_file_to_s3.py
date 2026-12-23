# Script: 013_upload_file_to_s3.py

import boto3  # Import Boto3

def upload_file_to_s3(file_name, bucket_name, object_name=None):
    """
    Upload a file to an S3 bucket.

    Args:
        file_name (str): Path to the file to upload.
        bucket_name (str): S3 bucket name.
        object_name (str, optional): S3 object name. If not specified, file_name is used.
    """
    if object_name is None:
        object_name = file_name

    try:
        # Initialize S3 client
        s3 = boto3.client('s3')

        # Upload file to the specified bucket
        s3.upload_file(file_name, bucket_name, object_name)
        print(f"{file_name} uploaded to {bucket_name} as {object_name}.")
    except Exception as e:
        print(f"Error uploading file to S3: {e}")

# Example usage
if __name__ == "__main__":
    upload_file_to_s3('myfile.txt', 'mybucket')
