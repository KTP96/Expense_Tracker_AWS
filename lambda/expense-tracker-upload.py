import json
import boto3
import os
from botocore.config import Config

s3=boto3.client("s3",config=Config(signature_version="s3v4"))
BUCKET_NAME=os.environ["BUCKET_NAME"]

def lambda_handler(event, context):
    file_name="receipt-from-lambda.txt"

    url = s3.generate_presigned_url(
        ClientMethod="put_object",
        Params={
            "Bucket":BUCKET_NAME,
            "Key":f"receipts/{file_name}"
        },
        ExpiresIn=300
    )

    return {
        "statusCode":200,
        "body": json.dumps({
            "upload_url":url,
            "key":f"receipts/{file_name}"
        })
    }
