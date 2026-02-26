'''
https://min.io/docs/minio/linux/developers/python/API.html
https://github.com/minio/minio-py/blob/master/examples/fget_object.py

def main():

    #try:
    #    main()
    #except S3Error as exc:
    #    print("error occurred.", exc)

    # The file to upload, change this path if needed
    source_file = "test-file.txt"

    # The destination bucket and filename on the MinIO server
    bucket_name = "python-test-bucket"
    destination_file = "t2.txt"
    
    # Make the bucket if it doesn't exist.
    found = client.bucket_exists(bucket_name)
    if not found:
        client.make_bucket(bucket_name)
        print("Created bucket", bucket_name)
    else:
        print("Bucket", bucket_name, "already exists")

    # Upload the file, renaming it in the process
    client.fput_object(
        bucket_name, destination_file, source_file,
    )
    print(
        source_file, "successfully uploaded as object",
        destination_file, "to bucket", bucket_name,
    )

# upload from disk
client.fput_object(bucket_name, destination_file, source_file)

# download to disk
a = client.fget_object("python-test-bucket", "my-test-file.txt", "afile.txt")

# download to python object

try:
    response = client.get_object("python-test-bucket", "my-test-file.txt")
    data = response.read().decode('utf-8')
    
finally:
    response.close()
    response.release_conn()

# upload from python object

with open('test.txt', 'r') as f:
    y = f.read()

from io import BytesIO

data_bytes = y.encode('utf-8')
bytes_data = BytesIO(data_bytes)

client.put_object("python-test-bucket", "t3.txt", bytes_data, len(data_bytes), content_type="text/plain")

# Generate a temporary presigned URL for GET operation

url = client.presigned_get_object("python-test-bucket", "t3.txt", expires=timedelta(hours=24))

# delete file

client.remove_object("python-test-bucket", "t3.txt")

# update from py object

from io import BytesIO

# Create data
data = BytesIO(b"updated content")

result = client.put_object(
    "my-bucket",
    "my-object",
    data,
    length=len(data.getvalue()),
    content_type="text/plain"
)[1]

public url: https://minio-123.com/p/q/rss.xml
'''

from minio.error import S3Error
from minio import Minio

def minio_create_client():
    
    client = Minio(
        environ["MINIO_SERVER"],
        environ["MINIO_ACCESS_KEY"],
        environ["MINIO_SECRET_KEY"],
    )

    return client

def minio_make_bucket_public(client, bucket_name):
    
    # Make bucket public readable
    policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Principal": {"AWS": "*"},
                "Action": ["s3:GetObject"],
                "Resource": ["arn:aws:s3:::bucket-name/*"]
            }
        ]
    }
    
    client.set_bucket_policy(bucket_name, policy)[1][2]
    
    return True

def upload_large_file(client, bucket_name, object_name, file_path):

    '''
    upload_large_file(client, bucket_name, object_name, file_path)
    '''

    file_size = os.path.getsize(file_path)
    part_size = 5 * 1024 * 1024  # 5MB

    try:
        # Initiate multipart upload
        result = client.create_multipart_upload(bucket_name, object_name)
        upload_id = result.upload_id

        # Upload parts
        parts = []
        with open(file_path, 'rb') as file:
            part_number = 1
            while True:
                data = file.read(part_size)
                if not data:
                    break
                etag = client.put_object_part(
                    bucket_name, object_name, upload_id, part_number, data
                )
                parts.append({
                    'PartNumber': part_number,
                    'ETag': etag
                })
                part_number += 1
                print(f"Uploaded part {part_number-1}")

        # Complete multipart upload
        result = client.complete_multipart_upload(
            bucket_name, object_name, upload_id, parts
        )
        print(f"Upload completed. ETag: {result.etag}")

    except S3Error as exc:
        print(f"Error occurred: {exc}")

def upload_large_bytes(client, bucket_name, object_name, data_bytes):
    '''
    upload_large_bytes(client, bucket_name, object_name, data_bytes)
    '''

    part_size = 5 * 1024 * 1024  # 5MB

    try:
        # Initiate multipart upload
        result = client.create_multipart_upload(bucket_name, object_name)
        upload_id = result.upload_id

        # Upload parts
        parts = []
        data_stream = io.BytesIO(data_bytes)
        total_size = len(data_bytes)
        part_number = 1
        bytes_uploaded = 0

        while bytes_uploaded < total_size:
            part_data = data_stream.read(part_size)
            etag = client.put_object_part(
                bucket_name, object_name, upload_id, part_number, part_data
            )
            parts.append({
                'PartNumber': part_number,
                'ETag': etag
            })
            bytes_uploaded += len(part_data)
            part_number += 1
            print(f"Uploaded part {part_number-1}, {bytes_uploaded}/{total_size} bytes")

        # Complete multipart upload
        result = client.complete_multipart_upload(
            bucket_name, object_name, upload_id, parts
        )
        print(f"Upload completed. ETag: {result.etag}")

    except S3Error as exc:
        print(f"Error occurred: {exc}")