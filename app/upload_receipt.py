import boto3
from pathlib import Path

BUCKET_NAME="expense-tracker-receipts-tulasi"
file_path=Path("uploads/test-receipt.txt")

s3=boto3.client("s3")
s3.upload_file(
    Filename=str(file_path),
    Bucket=BUCKET_NAME,
    Key=f"receipts/{file_path}"
)
print(f"Uploaded {file_path} to s3://{BUCKET_NAME}/receipts/{file_path.name}")