import boto3

# sts = boto3.client("sts")
# print(sts.get_caller_identity())

region = "us-east-1"
s3 = boto3.client("s3", region_name=region)

allowed_tags = [
    {"Key": "environment", "Value": "dev"},
    {"Key": "company", "Value": "chase"},
    {"Key": "location", "Value": "dallas"}
]

def create_bucket(bucket_name, tags):
    s3.create_bucket(Bucket=bucket_name)
    s3.put_bucket_tagging(
        Bucket=bucket_name,
        Tagging={
            'TagSet': tags
        }
    )
    print(f"Bucket {bucket_name} created successfully!")
    
print(s3.meta.endpoint_url)
print(s3.meta.region_name)

create_bucket("create-this-test-bucket-gus-two", allowed_tags)
