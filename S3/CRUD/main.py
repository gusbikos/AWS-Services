import boto3

s3 = boto3.client("s3")

allowed_tags = [{
    "enviornment": {"dev", "int", "prod"},
    "company": {"chase", "verizon", "citibank"},
    "location": {"dallas", "new york", "florida"}
}]

def create_bucket(bucket_name):
    s3.create_bucket(Bucket=bucket_name,Tags=allowed_tags)
    
