import boto3

s3 = boto3.client("s3")

response = s3.get_bucket_location(
    Bucket="my-devops-bucket"
)

region = response["LocationConstraint"] or "ap-south-1"

print("Bucket Region:", region)