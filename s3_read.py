import boto3
def lambda_handler(event, context):
    s3 = boto3.client("s3")
    obj = s3.get_object(Bucket="my-bucket", Key="data.json")
    return {"size": obj["ContentLength"]}
