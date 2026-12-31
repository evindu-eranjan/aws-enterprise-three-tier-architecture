import json
import os
import boto3

from functools import lru_cache

AWS_REGION = os.getenv(
    "AWS_REGION",
    "ap-southeast-1"
)

DB_SECRET_NAME = os.getenv(
    "DB_SECRET_NAME",
    "enterprise/3tier/database/app"
)

DB_SSL_ROOT_CERT = os.getenv(
    "DB_SSL_ROOT_CERT",
    "/etc/ssl/certs/rds-global-bundle.pem"
)


@lru_cache(maxsize=1)
def get_database_secret():
    client = boto3.client(
        "secretsmanager",
        region_name=AWS_REGION
    )

    response = client.get_secret_value(
        SecretId=DB_SECRET_NAME
    )

    secret = json.loads(response["SecretString"])

    return secret
