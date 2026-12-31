import boto3
ec2 = boto3.client("ec2", region_name="ap-south-1")
try:
    response = ec2.describe_instances()

    if not response['Reservations']:
        raise ValueError("No EC2 instances available in ap-south-1.")
    
    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            print(instance["InstanceId"],instance["State"]["Name"])

except ValueError as e:
    print(f"Availability Error: {e}") 