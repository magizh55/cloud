#!/usr/bin/env python3
"""
Simple Multi-Cloud Replication Script
Upload files to AWS S3, Google Cloud Storage (GCP), and Azure Blob Storage
"""

import boto3
from google.cloud import storage
from azure.storage.blob import BlobServiceClient
import os

# AWS S3 Configuration
def upload_to_s3(file_path, bucket_name, object_name=None):
    """
    Upload a file to AWS S3
    :param file_path: Path to file to upload
    :param bucket_name: Bucket to upload to
    :param object_name: S3 object name. If not specified, file_path is used
    :return: True if file was uploaded, else False
    """
    if object_name is None:
        object_name = os.path.basename(file_path)
    
    s3_client = boto3.client('s3')
    try:
        s3_client.upload_file(file_path, bucket_name, object_name)
        print(f"Successfully uploaded {file_path} to S3 bucket {bucket_name}")
        return True
    except Exception as e:
        print(f"Error uploading to S3: {e}")
        return False

# Google Cloud Storage Configuration
def upload_to_gcs(file_path, bucket_name, blob_name=None):
    """
    Upload a file to Google Cloud Storage
    :param file_path: Path to file to upload
    :param bucket_name: GCS bucket name
    :param blob_name: Name of the blob. If not specified, file_path is used
    :return: True if file was uploaded, else False
    """
    if blob_name is None:
        blob_name = os.path.basename(file_path)
    
    try:
        storage_client = storage.Client()
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(blob_name)
        blob.upload_from_filename(file_path)
        print(f"Successfully uploaded {file_path} to GCS bucket {bucket_name}")
        return True
    except Exception as e:
        print(f"Error uploading to GCS: {e}")
        return False

# Azure Blob Storage Configuration
def upload_to_azure(file_path, connection_string, container_name, blob_name=None):
    """
    Upload a file to Azure Blob Storage
    :param file_path: Path to file to upload
    :param connection_string: Azure storage connection string
    :param container_name: Container name
    :param blob_name: Name of the blob. If not specified, file_path is used
    :return: True if file was uploaded, else False
    """
    if blob_name is None:
        blob_name = os.path.basename(file_path)
    
    try:
        blob_service_client = BlobServiceClient.from_connection_string(connection_string)
        blob_client = blob_service_client.get_blob_client(container=container_name, blob=blob_name)
        
        with open(file_path, "rb") as data:
            blob_client.upload_blob(data, overwrite=True)
        print(f"Successfully uploaded {file_path} to Azure container {container_name}")
        return True
    except Exception as e:
        print(f"Error uploading to Azure: {e}")
        return False

# Main multi-cloud upload function
def multi_cloud_upload(file_path, s3_bucket=None, gcs_bucket=None, azure_config=None):
    """
    Upload file to multiple cloud providers
    :param file_path: Path to file to upload
    :param s3_bucket: AWS S3 bucket name (optional)
    :param gcs_bucket: GCS bucket name (optional)
    :param azure_config: Dict with 'connection_string' and 'container_name' (optional)
    """
    results = {}
    
    if s3_bucket:
        results['s3'] = upload_to_s3(file_path, s3_bucket)
    
    if gcs_bucket:
        results['gcs'] = upload_to_gcs(file_path, gcs_bucket)
    
    if azure_config:
        results['azure'] = upload_to_azure(
            file_path,
            azure_config['connection_string'],
            azure_config['container_name']
        )
    
    return results

if __name__ == "__main__":
    # Example usage
    file_to_upload = "example.txt"
    
    # Configure your cloud storage buckets/containers
    results = multi_cloud_upload(
        file_path=file_to_upload,
        s3_bucket="my-s3-bucket",
        gcs_bucket="my-gcs-bucket",
        azure_config={
            'connection_string': 'your-azure-connection-string',
            'container_name': 'my-azure-container'
        }
    )
    
    print("\nUpload Results:")
    for cloud, success in results.items():
        status = "✓ Success" if success else "✗ Failed"
        print(f"{cloud.upper()}: {status}")
