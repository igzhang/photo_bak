from __future__ import annotations
import anyio
from datetime import datetime

DEFAULT_STR = "1970-01-01T09:27:57.348669+00:00"

async def read_last_timestamp_str(path: str | anyio.Path) -> str:
    """异步读取 ISO 时间字符串，失败返回DEFAULT_STR"""
    try:
        async with await anyio.open_file(path, "r", encoding="utf-8") as f:
            raw = (await f.read()).strip()
    except (FileNotFoundError, OSError):
        return DEFAULT_STR

    if not raw:
        return DEFAULT_STR

    # 简单校验：能解析就认为合法
    try:
        datetime.fromisoformat(raw)
        return raw
    except ValueError:
        return DEFAULT_STR
    

async def write_last_timestamp_str(path: str | anyio.Path, ts_str: str):
    """异步写入 ISO 时间字符串"""
    async with await anyio.open_file(path, "w", encoding="utf-8") as f:
        await f.write(ts_str)
