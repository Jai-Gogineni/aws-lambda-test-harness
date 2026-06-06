"""Integration test runner for deployed Lambda functions."""
import json
from dataclasses import dataclass
from typing import Optional

import boto3


@dataclass
class IntegrationConfig:
    function_name: str
    region: str = "us-east-1"
    qualifier: Optional[str] = None
    timeout: int = 30


class IntegrationRunner:
    """Run integration tests against deployed Lambda functions."""

    def __init__(self, config: IntegrationConfig):
        self.config = config
        self.client = boto3.client("lambda", region_name=config.region)

    def invoke(self, event: dict) -> dict:
        """Invoke deployed Lambda and return parsed response."""
        params = {
            "FunctionName": self.config.function_name,
            "InvocationType": "RequestResponse",
            "Payload": json.dumps(event),
        }
        if self.config.qualifier:
            params["Qualifier"] = self.config.qualifier

        response = self.client.invoke(**params)
        payload = json.loads(response["Payload"].read())

        return {
            "status_code": response["StatusCode"],
            "payload": payload,
            "executed_version": response.get("ExecutedVersion"),
            "function_error": response.get("FunctionError"),
        }

    def invoke_async(self, event: dict) -> str:
        """Invoke Lambda asynchronously."""
        response = self.client.invoke(
            FunctionName=self.config.function_name,
            InvocationType="Event",
            Payload=json.dumps(event),
        )
        return response["ResponseMetadata"]["RequestId"]
