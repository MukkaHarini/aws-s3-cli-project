#!/bin/bash

# Replace these with unique bucket names
BUCKET1="my-aws-bucket-1-unique"
BUCKET2="my-aws-bucket-2-unique"

# Create buckets
aws s3 mb s3://$BUCKET1
aws s3 mb s3://$BUCKET2

echo "Buckets created: $BUCKET1, $BUCKET2"

# Delete buckets
aws s3 rb s3://$BUCKET1 --force
aws s3 rb s3://$BUCKET2 --force

echo "Buckets deleted: $BUCKET1, $BUCKET2"