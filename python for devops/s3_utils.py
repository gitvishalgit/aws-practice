import boto3

# s3 = boto3.resource('s3', region_name='ap-south-1')

# for  bucket in s3.buckets.all():
#     print(bucket.name)
# -------------------------------------------------------------

s3 = boto3.client('s3',region_name='ap-south-1')
file_name = "E:\python for devops\self-api.py"
object_name = "self-api.py"
bucket = "github-s3-staticbucket"
response = s3.upload_file(file_name,bucket,object_name)

def upload_to_s3():
    response = s3.upload_file(file_name,bucket,object_name)
    return response.()

upload_to_s3()