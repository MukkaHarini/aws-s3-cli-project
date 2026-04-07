import boto3

# Initialize S3 client
s3 = boto3.client('s3')

def create_bucket(bucket_name, region='us-east-1'):
    try:
        s3.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={'LocationConstraint': region}
        )
        print(f"Bucket '{bucket_name}' created successfully!")
    except Exception as e:
        print(f"Error creating bucket: {e}")

def delete_bucket(bucket_name):
    try:
        s3.delete_bucket(Bucket=bucket_name)
        print(f"Bucket '{bucket_name}' deleted successfully!")
    except Exception as e:
        print(f"Error deleting bucket: {e}")

if __name__ == "__main__":
    bucket1 = "my-aws-bucket-1-unique"
    bucket2 = "my-aws-bucket-2-unique"

    # Create buckets
    create_bucket(bucket1)
    create_bucket(bucket2)

    # Delete buckets
    delete_bucket(bucket1)
    delete_bucket(bucket2)