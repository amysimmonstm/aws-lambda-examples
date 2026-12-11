import boto3
def lambda_handler(event, context):
    table = boto3.resource("dynamodb").Table("Users")
    table.put_item(Item={"id": event["id"], "name": event["name"]})
    return {"status": "inserted"}
