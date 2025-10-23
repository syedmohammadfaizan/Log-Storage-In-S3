import boto3

s3 = boto3.client('s3')
bucket_name = 'pp-logs-bucket'

def lambda_handler(event, context):
    try:
        s3.put_object(
            Bucket=bucket_name,
            Key=f"test-log-{context.aws_request_id}.txt",
            Body="This is a test log"
        )
        return {"status": "success"}
    except Exception as e:
        print("Error:", e)
        raise e
