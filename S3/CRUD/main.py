import boto3
from botocore.exceptions import ClientError

# sts = boto3.client("sts")
# print(sts.get_caller_identity())
s3 = boto3.client("s3")

# -----------------------------
# VALIDATION RULES
# -----------------------------
# Allowed values ONLY for nested "tags"
allowed_tag_values = {
    "owner": {
        "engineering team A",
        "engineering team B",
        "engineering team C",
    },
    "access_level": {
        "confidential",
        "non-confidential",
        "public",
    },
    "business-unit": {
        "finance",
        "home loans",
        "car loans",
    },
}

allowed_tags = [{
    "user": "gus",
    "enviornment": "dev",
    "company": "chase",
    "tags": {
        "owner": "engineering team A",
        "access_level": "confidential",
        "business-unit": "finance"
    }
}]

# Check if bucket already exists
def bucket_exists(bucket_name):
    # Returns True if bucket exists, False if it does not.
    try:
        s3.head_bucket(Bucket=bucket_name)
        return True
    except ClientError:
        return False

# Validate Tags -> nested tag values
def validate_nested_tags(tag_object):
    nested_tags = tag_object["tags"]

    for key, value in nested_tags.items():
        if key not in allowed_tag_values:
            raise ValueError(
                f"Invalid tag key: {key}."
                f"Allowed values: {allowed_tag_values[key]}"
            )
            
        if value not in allowed_tag_values[key]:
            raise ValueError(
                f"Invalid value '{value}' for '{key}'. "
                f"Allowed values: {allowed_tag_values[key]}"
            )

# Converts to "Key": "", "Value": "" format -> this is how S3 must read it
def convert_to_s3_format(tag_object):
    nested = tag_object["tags"]
    return [{"Key": key, "Value": value} for key, value in nested.items()]


# -----------------------------
# CRUD OPERATIONS
# -----------------------------
# CREATE
# Create the bucket passing down each function for validation checks and setting bucket name and tags accordingly.
def create_bucket(bucket_name):
    tag_object = allowed_tags[0]
    
    validate_nested_tags(tag_object)
    
    if bucket_exists(bucket_name):
        print(f"Bucket '{bucket_name}' already exists.")
        return 
        
    s3_tags = convert_to_s3_format(tag_object)
    
    s3.create_bucket(Bucket=bucket_name)
    s3.put_bucket_tagging(
        Bucket=bucket_name,
        Tagging={
            'TagSet': s3_tags
        }
    )
    print(f"Bucket {bucket_name} created successfully!")

# READ
def get_bucket_tags(bucket_name):
    response = s3.get_bucket_tagging(Bucket=bucket_name)
    tags = response.get("TagSet", [])
    print(f"Tags for bucket '{bucket_name}': {tags}")
    return tags

# UPDATE
def update_bucket_tags(bucket_name, new_tag_object):
    validate_nested_tags(new_tag_object)
    s3.put_bucket_tagging(Bucket=bucket_name, Tagging={"TagSet": convert_to_s3_format(new_tag_object)})
    print(f"Bucket '{bucket_name}' tags updated succesfully.")
    
# DELETE
def delete_bucket(bucket_name):
    # Before deleting bucket, must ensure it is empty to avoid "BucketNotEmpty" error
    objects = s3.list_objects_v2(Bucket=bucket_name).get("Contents", [])
    for obj in objects:
        s3.delete_object(Bucket=bucket_name, Key=obj["Key"])
    s3.delete_bucket(Bucket=bucket_name)
    print(f"Bucket '{bucket_name}' deleted succesfully.")

if __name__ == "__main__":
    bucket_name = "create-this-test-bucket-gus-one"
    
    # Create
    create_bucket(bucket_name)
    #Read
    get_bucket_tags(bucket_name)
    # Update
    new_tags = {
        "user": "gus",
        "environment": "dev",
        "company": "chase",
        "tags": {
            "owner": "engineering team B",
            "access_level": "public",
            "business-unit": "home loans"
        }
    }
    update_bucket_tags(bucket_name, new_tags)
    
    # Read again to confirm update
    get_bucket_tags(bucket_name)
    
    #Delete
    delete_bucket(bucket_name)
    
# print(s3.meta.endpoint_url)
# print(s3.meta.region_name)


