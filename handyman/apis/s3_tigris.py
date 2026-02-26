import boto3, json

client = boto3.client('s3', endpoint_url='https://fly.storage.tigris.dev')

response = client.list_buckets()

for bucket in response['Buckets']:
    print(f'{bucket["Name"]}')

bucket_name = 'recercercrece'

response = svc.list_objects_v2(Bucket=bucket_name)

for obj in response['Contents']:
    print(f'{obj["Key"]}')

response = svc.upload_file('bar.txt', bucket_name, 'bar2.txt')
response = svc.download_file(bucket_name, 'bar2.txt', 'bar-downloaded.txt')

data = b'This is some byte'

s3.put_object(
    Bucket=bucket_name,
    Key='remote_file.txt',
    Body=data,
    ContentType='text/plain'
)

response = s3.get_object(Bucket=bucket_name, Key='remote_file.txt')
content = response['Body'].read()
content.decode()