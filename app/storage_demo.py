"""Лабораторная работа № 9: работа с S3-совместимым объектным хранилищем.

Параметры подключения берутся только из переменных окружения (.env),
в исходном коде секретов нет.
"""
import os
import sys
from dataclasses import dataclass

import boto3
from dotenv import load_dotenv

REQUIRED = ["STORAGE_ENDPOINT", "STORAGE_BUCKET", "STORAGE_ACCESS_KEY", "STORAGE_SECRET_KEY"]


@dataclass
class StorageConfig:
    endpoint: str
    bucket: str
    access_key: str
    secret_key: str
    region: str = "us-east-1"

    @classmethod
    def from_env(cls):
        load_dotenv()
        missing = [name for name in REQUIRED if not os.getenv(name)]
        if missing:
            raise RuntimeError("Не заданы переменные окружения: " + ", ".join(missing))
        return cls(
            endpoint=os.getenv("STORAGE_ENDPOINT"),
            bucket=os.getenv("STORAGE_BUCKET"),
            access_key=os.getenv("STORAGE_ACCESS_KEY"),
            secret_key=os.getenv("STORAGE_SECRET_KEY"),
            region=os.getenv("STORAGE_REGION") or "us-east-1",
        )


def make_client(cfg):
    return boto3.client(
        "s3",
        endpoint_url=cfg.endpoint,
        aws_access_key_id=cfg.access_key,
        aws_secret_access_key=cfg.secret_key,
        region_name=cfg.region,
    )


def ensure_bucket(client, bucket):
    existing = [b["Name"] for b in client.list_buckets().get("Buckets", [])]
    if bucket not in existing:
        client.create_bucket(Bucket=bucket)


def upload(client, bucket, local_path, key):
    client.upload_file(local_path, bucket, key, ExtraArgs={"Metadata": {"project": "cloud-catalog", "lab": "9"}})


def list_objects(client, bucket, prefix):
    response = client.list_objects_v2(Bucket=bucket, Prefix=prefix)
    return [(obj["Key"], obj["Size"]) for obj in response.get("Contents", [])]


def download(client, bucket, key, local_path):
    client.download_file(bucket, key, local_path)


def main():
    try:
        cfg = StorageConfig.from_env()
    except RuntimeError as err:
        print(err)
        sys.exit(1)

    client = make_client(cfg)
    ensure_bucket(client, cfg.bucket)

    source = "uploads/services.json"
    key = "lab9/services.json"
    upload(client, cfg.bucket, source, key)
    print(f"Файл {source} загружен как {cfg.bucket}/{key}")

    print("Объекты с префиксом lab9/:")
    for name, size in list_objects(client, cfg.bucket, "lab9/"):
        print(f"  {name}  {size} байт")

    target = "uploads/downloaded_services.json"
    download(client, cfg.bucket, key, target)
    with open(source, "rb") as a, open(target, "rb") as b:
        same = a.read() == b.read()
    print(f"Файл получен обратно: {target}; содержимое совпадает: {same}")

    meta = client.head_object(Bucket=cfg.bucket, Key=key)["Metadata"]
    print("Метаданные объекта:", meta)


if __name__ == "__main__":
    main()
