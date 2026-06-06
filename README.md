# AWS Lambda Test Harness

[![CI](https://github.com/Jai-Gogineni/aws-lambda-test-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/Jai-Gogineni/aws-lambda-test-harness/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/downloads/)

Comprehensive testing harness for AWS Lambda functions with local invocation, integration testing, and event builder utilities.

## Architecture

```mermaid
graph TB
    subgraph Test Harness
        LI[Local Invoker] --> |Mock Context| FN[Lambda Function]
        IR[Integration Runner] --> |boto3| DEPLOYED[Deployed Lambda]
        EB[Event Builder] --> LI
        EB --> IR
    end

    subgraph Event Sources
        API[API Gateway] --> EB
        S3[S3 Events] --> EB
        DDB[DynamoDB Streams] --> EB
    end

    subgraph Validation
        FN --> RV[Response Validator]
        DEPLOYED --> RV
        RV --> REPORT[Test Report]
    end
```

## Quick Start

```bash
git clone https://github.com/Jai-Gogineni/aws-lambda-test-harness.git
cd aws-lambda-test-harness
pip install -r requirements.txt
pytest tests/ -v
```

## Project Structure

```
├── src/
│   └── harness/
│       ├── local_invoker.py       # Local Lambda invocation
│       ├── integration_runner.py  # Deployed Lambda testing
│       └── event_builder.py       # Test event factory
├── events/
│   ├── api_gateway_event.json
│   ├── s3_event.json
│   └── dynamodb_event.json
├── template.yaml                  # SAM template
├── tests/
│   └── test_local_invoker.py
├── requirements.txt
└── .github/workflows/ci.yml
```

## Features

- **Local Invoker** — Test Lambda functions without deployment
- **Integration Runner** — Validate deployed functions via boto3
- **Event Builder** — Factory for API Gateway, S3, DynamoDB events
- **SAM Template** — Ready-to-deploy infrastructure

## License

MIT
