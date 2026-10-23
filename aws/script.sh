#!/bin/bash
set -euo pipefail

export AWS_ACCESS_KEY_ID=test
export AWS_SECRET_ACCESS_KEY=test
export AWS_DEFAULT_REGION=ap-northeast-1

AWS_ENDPOINT_URL="http://localhost:4566"
BUCKET_NAME="video-uploads"
QUEUE_NAME="video-metadata-queue"

aws_local() {
  aws --endpoint-url "$AWS_ENDPOINT_URL" "$@"
}

# 1. Create S3 bucket if it doesn't exist
echo "Checking S3 bucket..."

if ! aws_local s3api head-bucket \
  --bucket "$BUCKET_NAME" 2>/dev/null; then

  aws_local s3api create-bucket \
    --bucket "$BUCKET_NAME" \
    --create-bucket-configuration \
    LocationConstraint="$AWS_DEFAULT_REGION"
fi

# 2. Create SQS queue (idempotent for same attributes)
echo "Creating SQS queue..."

QUEUE_URL=$(aws_local sqs create-queue \
  --queue-name "$QUEUE_NAME" \
  --query QueueUrl \
  --output text)

# 3. Retrieve SQS ARN
QUEUE_ARN=$(aws_local sqs get-queue-attributes \
  --queue-url "$QUEUE_URL" \
  --attribute-names QueueArn \
  --query 'Attributes.QueueArn' \
  --output text)

echo "Queue URL: $QUEUE_URL"
echo "Queue ARN: $QUEUE_ARN"

# 4. Generate SQS policy
echo "Configuring SQS policy..."

jq -n \
  --arg arn "$QUEUE_ARN" \
  --arg bucket "$BUCKET_NAME" \
  '{
    Version: "2012-10-17",
    Statement: [{
      Sid: "AllowS3Events",
      Effect: "Allow",
      Principal: {
        Service: "s3.amazonaws.com"
      },
      Action: "sqs:SendMessage",
      Resource: $arn,
      Condition: {
        ArnEquals: {
          "aws:SourceArn": ("arn:aws:s3:::" + $bucket)
        }
      }
    }]
  }' >queue-policy.json

# 5. Wrap policy as an SQS attribute
jq -n \
  --rawfile policy queue-policy.json \
  '{Policy: $policy}' >queue-attributes.json

# 6. Apply SQS policy
aws_local sqs set-queue-attributes \
  --queue-url "$QUEUE_URL" \
  --attributes file://queue-attributes.json

# 7. Generate S3 event notification configuration
echo "Configuring S3 event notifications..."

jq -n \
  --arg arn "$QUEUE_ARN" \
  '{
    QueueConfigurations: [{
      Id: "video-upload-event",
      QueueArn: $arn,
      Events: ["s3:ObjectCreated:*"],
      Filter: {
        Key: {
          FilterRules: [{
            Name: "prefix",
            Value: "videos/"
          }]
        }
      }
    }]
  }' >notification.json

# 8. Apply notification configuration
aws_local s3api put-bucket-notification-configuration \
  --bucket "$BUCKET_NAME" \
  --notification-configuration file://notification.json

# 9. Verify notification configuration
echo "Verifying S3 notification configuration..."

aws_local s3api get-bucket-notification-configuration \
  --bucket "$BUCKET_NAME"

echo "S3 → SQS setup completed successfully!"
