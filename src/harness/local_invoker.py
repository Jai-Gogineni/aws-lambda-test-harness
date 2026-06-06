"""Local Lambda invocation for testing without deployment."""
import json
import importlib
from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class LambdaContext:
    """Mock Lambda context object."""
    function_name: str = "test-function"
    memory_limit_in_mb: int = 128
    invoked_function_arn: str = "arn:aws:lambda:us-east-1:123456789:function:test"
    aws_request_id: str = "test-request-id"
    log_group_name: str = "/aws/lambda/test-function"
    log_stream_name: str = "2024/01/01/[$LATEST]abc123"

    def get_remaining_time_in_millis(self) -> int:
        return 300000


@dataclass
class InvocationResult:
    """Result from a local Lambda invocation."""
    status_code: int
    body: Any
    duration_ms: float
    logs: list = field(default_factory=list)
    error: Optional[str] = None


class LocalInvoker:
    """Invoke Lambda functions locally for testing."""

    def __init__(self, handler_path: str):
        """Initialize with handler path (e.g., 'src.handler.lambda_handler')."""
        self.handler_path = handler_path
        self._handler = None

    def _load_handler(self):
        """Dynamically load the handler function."""
        module_path, func_name = self.handler_path.rsplit(".", 1)
        module = importlib.import_module(module_path)
        self._handler = getattr(module, func_name)

    def invoke(self, event: dict, context: Optional[LambdaContext] = None) -> InvocationResult:
        """Invoke the Lambda function locally."""
        import time

        if not self._handler:
            self._load_handler()

        ctx = context or LambdaContext()
        start = time.time()

        try:
            result = self._handler(event, ctx)
            duration = (time.time() - start) * 1000

            if isinstance(result, dict):
                status_code = result.get("statusCode", 200)
                body = result.get("body", result)
            else:
                status_code = 200
                body = result

            return InvocationResult(
                status_code=status_code,
                body=body,
                duration_ms=round(duration, 2),
            )
        except Exception as e:
            duration = (time.time() - start) * 1000
            return InvocationResult(
                status_code=500,
                body=None,
                duration_ms=round(duration, 2),
                error=str(e),
            )
