from datetime import datetime
from typing import List, Optional
import asyncpg


async def fetch_incremental_original_paths(
    dsn: str,
    last_timestamp: str,
) -> List[str]:
    """
    从 asset 表中获取 fileCreatedAt 大于 last_timestamp 的记录，
    返回 originalPath 列的列表。
    """
    conn = await asyncpg.connect(dsn)
    try:
        if last_timestamp:
            query = """
                SELECT "originalPath", "createdAt"
                FROM asset
                WHERE "createdAt" > $1
                ORDER BY "createdAt" ASC
            """
            rows = await conn.fetch(query, datetime.fromisoformat(last_timestamp))
        else:
            query = """
                SELECT "originalPath", "createdAt"
                FROM asset
                ORDER BY "createdAt" ASC
            """
            rows = await conn.fetch(query)

        if not rows:
            return [], last_timestamp

        # 返回 originalPath 列组成的数组
        paths = [r["originalPath"] for r in rows]
        latest_time = rows[-1]["createdAt"].isoformat(timespec='microseconds')
        return paths, latest_time
    finally:
        await conn.close()
