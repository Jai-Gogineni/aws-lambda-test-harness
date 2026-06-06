"""Test event factory for building Lambda test events."""
import json
import uuid
from typing import Optional


class EventBuilder:
    """Factory for building Lambda test events from templates."""

    @staticmethod
    def api_gateway(
        method: str = "GET",
        path: str = "/",
        body: Optional[dict] = None,
        headers: Optional[dict] = None,
        query_params: Optional[dict] = None,
    ) -> dict:
        """Build an API Gateway proxy event."""
        return {
            "httpMethod": method,
            "path": path,
            "body": json.dumps(body) if body else None,
            "headers": headers or {"Content-Type": "application/json"},
            "queryStringParameters": query_params,
            "pathParameters": None,
            "requestContext": {
                "requestId": str(uuid.uuid4()),
                "stage": "test",
                "identity": {"sourceIp": "127.0.0.1"},
            },
            "isBase64Encoded": False,
        }

    @staticmethod
    def s3_event(bucket: str, key: str, event_name: str = "ObjectCreated:Put") -> dict:
        """Build an S3 event notification."""
        return {
            "Records": [{
                "eventSource": "aws:s3",
                "eventName": event_name,
                "s3": {
                    "bucket": {"name": bucket, "arn": f"arn:aws:s3:::{bucket}"},
                    "object": {"key": key, "size": 1024},
                },
            }]
        }

    @staticmethod
    def dynamodb_event(records: list) -> dict:
        """Build a DynamoDB Streams event."""
        return {
            "Records": [{
                "eventSource": "aws:dynamodb",
                "eventName": "INSERT",
                "dynamodb": {
                    "Keys": record.get("keys", {}),
                    "NewImage": record.get("new_image", {}),
                    "OldImage": record.get("old_image"),
                    "StreamViewType": "NEW_AND_OLD_IMAGES",
                },
            } for record in records]
        }
