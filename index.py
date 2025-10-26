import json
import os
import gzip
import boto3
from urllib.parse import unquote_plus


s3 = boto3.client('s3')


def handler(event, context):
    # S3 イベントからバケット名とオブジェクトキーを取得
    records = event.get('Records', [])
    if not records:
        print('No records in event')
        return {"statusCode": 200, "body": json.dumps({"message": "no records"})}

    record = records[0]
    bucket = record['s3']['bucket']['name']
    key = unquote_plus(record['s3']['object']['key'])

    print(f"Triggered by s3://{bucket}/{key}")

    try:
        obj = s3.get_object(Bucket=bucket, Key=key)
        body_bytes = obj['Body'].read()
        # gzipを解凍
        content = gzip.decompress(body_bytes).decode('utf-8', errors='replace')

        print('--- File Content Start ---')
        print(content)
        print('--- File Content End ---')
    except Exception as e:
        print(f"Error reading object: {e}")
        raise

    return {"statusCode": 200, "body": json.dumps({"bucket": bucket, "key": key})}

