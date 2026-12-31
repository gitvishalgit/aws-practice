import boto3
from botocore.exceptions import ClientError

try:
    s3 = boto3.client("s3")
    response = s3.list_buckets()

except ClientError as error:
    print("AWS Error:", error.response["Error"]["Code"])