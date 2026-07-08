import json
import boto3
import os
import uuid
from datetime import datetime, timezone
from botocore.config import Config

s3 = boto3.client("s3", config=Config(signature_version="s3v4"))
dynamodb_resource = boto3.resource("dynamodb")

BUCKET_NAME = os.environ["BUCKET_NAME"]
TABLE_NAME = os.environ["TABLE_NAME"]

def lambda_handler(event, context):
    table = dynamodb_resource.Table(TABLE_NAME)

    user_id = "user_001"
    receipt_id = str(uuid.uuid4())
    file_name = f"{receipt_id}.txt"
    s3_key = f"receipts/{user_id}/{file_name}"
    expense_date = datetime.now(timezone.utc).isoformat()

    table.put_item(
        Item={
            "user_id": user_id,
            "expense_date": expense_date,
            "receipt_id": receipt_id,
            "file_name": file_name,
            "s3_key": s3_key,
            "status": "PENDING_UPLOAD",
            "uploaded_at": expense_date
        }
    )

    upload_url = s3.generate_presigned_url(
        ClientMethod="put_object",
        Params={
            "Bucket": BUCKET_NAME,
            "Key": s3_key
        },
        ExpiresIn=300
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "receipt_id": receipt_id,
            "user_id": user_id,
            "s3_key": s3_key,
            "status": "PENDING_UPLOAD",
            "upload_url": upload_url
        })
    }