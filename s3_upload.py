import boto3
def lambda_handler(event, context):
    s3 = boto3.client("s3")
    s3.put_object(Bucket="my-bucket", Key="hello.txt", Body=b"Hello!")
    return {"status": "uploaded"}
