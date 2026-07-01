import boto3

BUCKET_NAME="expense-tracker-receipts-tulasi"

s3 = boto3.client("s3")

response = s3.list_objects_v2(
    Bucket=BUCKET_NAME,
    Prefix="receipts/"
)
print("Files in the bucket:\n")
print(response)

if "Contents" in response:
    for obj in response("Contents"):
        print(obj["Key"])
else:
    print("No files found")
