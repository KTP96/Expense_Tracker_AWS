import boto3

BUCKET_NAME="expense-tracker-receipts-tulasi"
s3=boto3.client("s3")

url=s3.generate_presigned_url(
    ClientMethod="put_object",
    Params={
        "Bucket":BUCKET_NAME,
        "Key": "receipts/uploaded-from-url.txt"
    },
    ExpiresIn=300
)

print(url)