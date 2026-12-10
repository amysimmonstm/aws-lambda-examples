import boto3
def lambda_handler(event, context):
    sns = boto3.client("sns")
    sns.publish(TopicArn="arn:aws:sns:us-east-1:123456789012:my-topic", Message="Hello!")
    return {"status": "published"}
