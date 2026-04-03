import json
import boto3
from datetime import datetime
from decimal import Decimal
import uuid

dynamodb = boto3.resource('dynamodb')
s3 = boto3.client('s3')

TABLE_NAME = 'tweets_data'
BUCKET_NAME = 'tweet-archive-harshith-final'

def lambda_handler(event, context):
    print("Received event:", event)

    try:
        # Extract data
        temperature = event.get('temperature')
        topic = event.get('mqtt_topic', 'unknown')

        # Convert float → Decimal
        temperature = Decimal(str(temperature))

        # Extract device_id
        device_id = topic.split('/')[1] if '/' in topic else 'unknown'

        # Timestamp
        timestamp = datetime.utcnow().isoformat()

        # Unique ID (IMPORTANT FIX)
        tweet_id = str(uuid.uuid4())

        # Prepare item
        item = {
            'tweet_id': tweet_id,  # REQUIRED KEY
            'device_id': device_id,
            'timestamp': timestamp,
            'temperature': temperature,
            'unit': 'Celsius'
        }

        # Store in DynamoDB
        table = dynamodb.Table(TABLE_NAME)
        table.put_item(Item=item)

        # Store in S3
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=f"iot-data/{device_id}_{timestamp}.json",
            Body=json.dumps(item, default=str)
        )

        print("SUCCESS: Data stored")

    except Exception as e:
        print("ERROR:", str(e))