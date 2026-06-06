"""Tests for local Lambda invoker."""
import pytest
from src.harness.local_invoker import LocalInvoker, LambdaContext, InvocationResult
from src.harness.event_builder import EventBuilder


class TestLambdaContext:
    def test_default_context(self):
        ctx = LambdaContext()
        assert ctx.function_name == "test-function"
        assert ctx.memory_limit_in_mb == 128
        assert ctx.get_remaining_time_in_millis() == 300000


class TestEventBuilder:
    def test_api_gateway_event(self):
        event = EventBuilder.api_gateway(method="POST", path="/users", body={"name": "Test"})
        assert event["httpMethod"] == "POST"
        assert event["path"] == "/users"
        assert '"name"' in event["body"]

    def test_s3_event(self):
        event = EventBuilder.s3_event(bucket="my-bucket", key="data/file.csv")
        assert event["Records"][0]["s3"]["bucket"]["name"] == "my-bucket"
        assert event["Records"][0]["s3"]["object"]["key"] == "data/file.csv"

    def test_dynamodb_event(self):
        records = [{"keys": {"id": {"S": "123"}}, "new_image": {"id": {"S": "123"}}}]
        event = EventBuilder.dynamodb_event(records)
        assert event["Records"][0]["eventSource"] == "aws:dynamodb"
        assert event["Records"][0]["dynamodb"]["Keys"] == {"id": {"S": "123"}}
