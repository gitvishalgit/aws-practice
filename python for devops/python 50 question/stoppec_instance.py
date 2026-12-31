import boto3

ec2 = boto3.client("ec2", region_name="ap-south-1")

response = ec2.describe_instances(
    Filters=[
        {
            "Name": "instance-state-name",
            "Values": ["stopped"]
        }
    ]
)
if not response['Reservations']:
        print("No EC2 instances available in ap-south-1.")
for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:
        print("Stopped:", instance["InstanceId"])