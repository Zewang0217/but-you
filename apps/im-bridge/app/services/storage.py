"""SeaweedFS S3 客户端（业务文件存储）"""

import boto3
from botocore.client import Config

from app.config import get_settings


def get_s3_client():
    s = get_settings()
    return boto3.client(
        "s3",
        endpoint_url=s.s3_endpoint,
        aws_access_key_id=s.s3_access_key,
        aws_secret_access_key=s.s3_secret_key,
        region_name=s.s3_region,
        config=Config(signature_version="s3v4"),
    )


def ensure_bucket():
    """确保业务 bucket 存在（启动时调用）"""
    s = get_settings()
    client = get_s3_client()
    try:
        client.head_bucket(Bucket=s.s3_bucket)
    except Exception:
        client.create_bucket(Bucket=s.s3_bucket)


def upload_bytes(key: str, data: bytes, content_type: str = "application/octet-stream") -> str:
    """上传文件，返回 s3:// URI"""
    s = get_settings()
    client = get_s3_client()
    client.put_object(Bucket=s.s3_bucket, Key=key, Body=data, ContentType=content_type)
    return f"s3://{s.s3_bucket}/{key}"
