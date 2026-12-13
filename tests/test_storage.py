import sys
from pathlib import Path

import boto3
from moto import mock_aws

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
from storage_demo import StorageConfig, list_objects, upload  # noqa: E402


@mock_aws
def test_upload_and_list(tmp_path):
    client = boto3.client("s3", region_name="us-east-1")
    client.create_bucket(Bucket="test-bucket")
    f = tmp_path / "a.txt"
    f.write_text("cloud")
    upload(client, "test-bucket", str(f), "lab9/a.txt")
    assert list_objects(client, "test-bucket", "lab9/") == [("lab9/a.txt", 5)]


def test_missing_env_is_reported(monkeypatch):
    for name in ["STORAGE_ENDPOINT", "STORAGE_BUCKET", "STORAGE_ACCESS_KEY", "STORAGE_SECRET_KEY"]:
        monkeypatch.setenv(name, "")
    try:
        StorageConfig.from_env()
    except RuntimeError as err:
        assert "STORAGE_BUCKET" in str(err)
    else:
        raise AssertionError("ожидалась ошибка конфигурации")
