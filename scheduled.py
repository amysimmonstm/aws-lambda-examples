import datetime
def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "body": f"Scheduled run at {datetime.datetime.utcnow().isoformat()}"
    }
