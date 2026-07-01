import boto3

BUCKET_NAME = "expense-tracker-receipts-tulasi"
s3=boto3.client("s3")

s3.download_file(
    Bucket=BUCKET_NAME,
    Key="receipts/uploads/test-receipt.txt",
    Filename="downloads/test-receipt.txt"
)

print("Download Completed")