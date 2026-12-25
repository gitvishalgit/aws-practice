from fastapi import FastAPI
from test_system.systems_utils import get_system_details
import boto3

s3 = boto3.resource("s3",region_name='ap-south-1')

app = FastAPI(title="Devops utility api")

@app.get("/hello")
def hello():
    return {"message":"Hello dosto welcome to the devops utility api"}

@app.get("/metrics")
def metrics():
    return get_system_details()

@app.get("/aws/s3")
def get_bucket():
    buckets = []
    for bucket in s3.buckets.all():
        buckets.append(bucket.name)
    return buckets
