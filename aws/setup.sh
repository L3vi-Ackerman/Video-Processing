#!/bin/bash

# NOTE: SQS requires the Policy attribute to be a JSON string, not a nested object. So you can’t pass this file directly to set-queue-attributes, and queue-attributes.json has to keep the escaped one-line version.
# jq -n --rawfile policy queue-policy.json '{Policy: $policy}' > queue-attributes.json

export AWS_ACCESS_KEY_ID=test
export AWS_SECRET_ACCESS_KEY=test
export AWS_DEFAULT_REGION=ap-northeast-1

# 1. Create the bucket
aws --endpoint-url http://localhost:4566 s3api create-bucket --bucket video-uploads --create-bucket-configuration LocationConstraint=ap-northeast-1

# 2. Create the queue
aws --endpoint-url http://localhost:4566 sqs create-queue --queue-name video-metadata-queue

# 3. Allow S3 to send messages to the queue
aws --endpoint-url http://localhost:4566 sqs set-queue-attributes --queue-url http://sqs.ap-northeast-1.localhost.localstack.cloud:4566/000000000000/video-metadata-queue --attributes file://queue-attributes.json

# 4. Tell the bucket to notify the queue on uploads
aws --endpoint-url http://localhost:4566 s3api put-bucket-notification-configuration --bucket video-uploads --notification-configuration file://notification.json

# 5. Verify
aws --endpoint-url http://localhost:4566 s3api get-bucket-notification-configuration --bucket video-uploads
