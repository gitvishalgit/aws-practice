import boto3

s3 = boto3.client("s3")

s3.upload_file(
    "application.zip", # file
    "my-devops-bucket", # Bucket name on s3
    "releases/application.zip" # Name/path the file will have inside S3
)

print("Upload completed")