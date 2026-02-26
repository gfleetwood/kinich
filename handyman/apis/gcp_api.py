import datetime, os
from google.cloud import storage
from google.oauth2 import service_account
from datetime import datetime, timezone, timedelta

os.environ["GCLOUD_PROJECT"] = ''
CREDENTIALS_FILE = ""
PROJECT = ''
bucketname = ""

def create_service_url(file_path):

    #create a credential to initialize the Storage client
    credentials = service_account.Credentials.from_service_account_file(CREDENTIALS_FILE)
    client = storage.Client(PROJECT, credentials)    
    
    #Get the time in UTC
    ini_time_for_now = datetime.now(timezone.utc)
    #Set the expiration time
    expiration_time = ini_time_for_now + timedelta(minutes = 1) 
    
    #Initialize the bucket and blob
    bucket = client.get_bucket(bucketname)
    blob = bucket.blob(file_path)
    
    #Get the signed URL
    url = blob.generate_signed_url(expiration = expiration_time)
    
    #Print the URL
    return(url)

def list_blobs(bucket_name):
    """Lists all the blobs in the bucket."""
    # bucket_name = "your-bucket-name"

    storage_client = storage.Client()

    # Note: Client.list_blobs requires at least package version 1.17.0.
    blobs = storage_client.list_blobs(bucket_name)

    # Note: The call returns a response only when the iterator is consumed.
    for blob in blobs:
        print(dir(blob))

def upload_to_gcs(bucket_name, source_file_path, destination_blob_name, credentials_file):

    # Initialize the Google Cloud Storage client with the credentials
    storage_client = storage.Client.from_service_account_json(credentials_file)
    # Get the target bucket
    bucket = storage_client.bucket(bucket_name)
    # Upload the file to the bucket
    blob = bucket.blob(destination_blob_name)
    blob.upload_from_filename(source_file_path)
    #blob.upload_from_string(bytes_data)

    print(f"File {source_file_path} uploaded to gs://{bucket_name}/{destination_blob_name}")
    
def upload_to_gcs_python_str(bucket_name, source_file_path, destination_blob_name, credentials_file):

    # Initialize the Google Cloud Storage client with the credentials
    storage_client = storage.Client.from_service_account_json(credentials_file)
    # Get the target bucket
    bucket = storage_client.bucket(bucket_name)
    # Upload the file to the bucket
    blob = bucket.blob(destination_blob_name)
    #blob.upload_from_filename(source_file_path)
    blob.upload_from_string(source_file_path)

    print(f"File {source_file_path} uploaded to gs://{bucket_name}/{destination_blob_name}")
    
def upload_to_folder(bucket_name, folder_path, file_name, string_data):

    storage_client = storage.Client.from_service_account_json(CREDENTIALS_FILE)
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(f"{folder_path}/{file_name}")
    blob.upload_from_string(string_data)
    print(f"String data uploaded to {folder_path}/{file_name} in bucket {bucket_name}")
    
    return(True)
    
def delete_blob(bucket_name, blob_name):
    """Deletes a blob from the bucket."""
    # bucket_name = "your-bucket-name"
    # blob_name = "your-object-name"

    storage_client = storage.Client()

    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    generation_match_precondition = None

    # Optional: set a generation-match precondition to avoid potential race conditions
    # and data corruptions. The request to delete is aborted if the object's
    # generation number does not match your precondition.
    blob.reload()  # Fetch blob metadata to use in generation_match_precondition.
    generation_match_precondition = blob.generation

    blob.delete(if_generation_match=generation_match_precondition)

    print(f"Blob {blob_name} deleted.")

def create_folder(bucket_name, folder_name):

    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    
    # The trailing slash is important to create a 'folder' structure
    blob = bucket.blob(folder_name + '/')
    blob.upload_from_string('this is a text')
    print(f"Folder {folder_name}/ created in bucket {bucket_name}")