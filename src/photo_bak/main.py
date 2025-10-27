import os
import anyio
from photo_bak.timestamp import read_last_timestamp_str, write_last_timestamp_str
from photo_bak.db import fetch_incremental_original_paths
# from photo_bak.compress import compress_files_7z
from photo_bak.package import compress_files_fast


async def run():
    db_host = os.getenv("DB_HOST", "localhost")
    db_port = int(os.getenv("DB_PORT", 5432))
    db_user = os.getenv("DB_USER", "postgres")
    db_password = os.getenv("DB_PASSWORD", "postgres")
    db_name = os.getenv("DB_NAME", "immich")
    compress_password = os.getenv("COMPRESS_PASSWORD", "your_password")
    back_dir = os.getenv("BAK_DIR", "/data")

    dsn = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

    last_timestamp_path = "/data/last_timestamp.txt"
    last_photo_timestamp = await read_last_timestamp_str(last_timestamp_path)
    paths, latest_time = await fetch_incremental_original_paths(dsn, last_photo_timestamp)

    if paths:
        print(f"Find incremental photos: {len(paths)} files")
        # await compress_files_7z(paths, f"/data/backup_{latest_time}.bak", compress_password)
        compress_files_fast(
            paths,
            output_dir=back_dir,
            password=compress_password,
            volume_size_mb=500
        )

        await write_last_timestamp_str(last_timestamp_path, latest_time)
    else:
        print("No new records found.")


def main():
    print("phto bak started...")
    anyio.run(run)
    print("photo bak finished...")


if __name__ == "__main__":
    main()
