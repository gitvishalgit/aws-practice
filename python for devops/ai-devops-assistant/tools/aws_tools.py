import boto3
from botocore.exceptions import ClientError, BotoCoreError
from langchain.tools import tool

@tool
def check_ec2_instance() -> str:
    """Retrieve EC2 instance IDs, states, types and availability zones."""
    try:
        ec2 = boto3.client("ec2")
        responce = ec2.describe_instances()
        instances = []
        for reservation in responce["Reservations"]:
            for instance in reservation["Instances"]:
                instance_id = instance["InstanceId"]
                state = instance["State"]["Name"]
                instance_type = instance["InstanceType"]
                zone = instance["Placement"]["AvailabilityZone"]

                instances.append(
                    f"Instance ID: {instance_id}\n"
                    f"State: {state}\n"
                    f"Type: {instance_type}\n"
                    f"Availability Zone: {zone}"
                )

        if not instances:
            return "No EC2 instances found."
        return "\n\n".join(instances)

    except (ClientError,BotoCoreError) as error:
        return f"AWS EC2 error: {error}"

@tool
def check_s3_buckets() -> str:
    """Retrieve S3 bucket names and creation dates."""
    try:
        s3 = boto3.client("s3")
        responce = s3.list_buckets()
        buckets = responce.get("Buckets", [])

        if not buckets:
            return "No s3 buckets found.."
        
        results = []
        for bucket in buckets:
            name = bucket["Name"]
            created = bucket["CreationDate"]

            results.append(
                f"Bucket Name: {name}\n"
                f"Created: {created}"
            )

        return "\n\n".join(results)
    
    except (ClientError, BotoCoreError) as error:
        return f"AWS S3 error: {error}"