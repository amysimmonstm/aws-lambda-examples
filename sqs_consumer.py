def lambda_handler(event, context):
    for record in event["Records"]:
        print("Message:", record["body"])
    return {"processed": len(event["Records"])}
