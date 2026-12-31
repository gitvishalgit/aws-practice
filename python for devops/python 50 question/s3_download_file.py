import boto3

s3 = boto3.client("s3")

s3.download_file(
    "my-devops-bucket", # bucket name
    "config/app.yaml", # folder for file saved
    "app.yaml" # file
)

print("Download completed")

