import json

def lambda_handler(event, context):
    name = None

    query_params = event.get("queryStringParameters")
    if isinstance(query_params, dict):
        name = query_params.get("name")

    if not name and event.get("body"):
        try:
            body = json.loads(event["body"]) if isinstance(event["body"], str) else event["body"]
            if isinstance(body, dict):
                name = body.get("name")
        except json.JSONDecodeError:
            pass

    if not name:
        name = event.get("name")

    if not name:
        name = "World"

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "message": f"Hello, {name}!"
        })
    }
