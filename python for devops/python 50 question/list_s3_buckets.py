import boto3

s3 = boto3.client("s3")

response = s3.list_buckets()

if not response["Buckets"]:
    print('No s3 buckets found in ap-south-1 region')
for bucket in response["Buckets"]:
    print(bucket["Name"])