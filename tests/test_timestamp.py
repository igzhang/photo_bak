import pytest
import tempfile
from pathlib import Path
from photo_bak.timestamp import read_last_timestamp_str, DEFAULT_STR, write_last_timestamp_str


@pytest.mark.asyncio
async def test_read_valid_iso():
    ts = "2025-10-21T09:27:57.348669+00:00"
    with tempfile.NamedTemporaryFile(mode='w+') as f:
        tmp_path = Path(f.name)
        f.write(ts)
        f.flush()
        assert await read_last_timestamp_str(tmp_path) == ts


@pytest.mark.asyncio
async def test_file_not_exist():
    assert await read_last_timestamp_str("tmp_path") == DEFAULT_STR


@pytest.mark.asyncio
async def test_empty_file():
    with tempfile.NamedTemporaryFile(mode='w+') as f:
        tmp_path = Path(f.name)
        f.write("")
        f.flush()
        assert await read_last_timestamp_str(tmp_path) == DEFAULT_STR


@pytest.mark.asyncio
async def test_write_file():
    ts = "2025-10-21T09:27:57.348669+00:00"
    with tempfile.NamedTemporaryFile(mode='w+') as f:
        tmp_path = Path(f.name)
        await write_last_timestamp_str(tmp_path, ts)
        # 读取验证
        read_ts = await read_last_timestamp_str(tmp_path)
        assert read_ts == ts
