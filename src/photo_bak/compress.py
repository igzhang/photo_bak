import anyio
import tempfile
from pathlib import Path
from typing import Sequence
from pathlib import Path


async def compress_files_7z(
    files: Sequence[Path],
    archive_path: Path,
    password: str,
) -> Path:
    """
    异步使用 7z 将多个文件压缩成单个加密归档，体积最小化。

    参数
    ----
    files : Sequence[Path]
        要压缩的文件列表
    archive_path : Path
        输出归档路径（*.7z）
    password : str
        加密密码

    返回
    ----
    Path
        输出归档路径（同 archive_path）
    """
    if not files:
        raise ValueError("files 不能为空")

    with tempfile.NamedTemporaryFile(mode='w+') as f:
        src_file_list_path = Path(f.name)
        for file in files:
            f.write(str(file) + "\n")
        f.flush()

        # 构造 7z 命令
        cmd = [
            "7z", "a", str(archive_path),
            f"@{src_file_list_path}",
            "-m0=lzma2", "-mx=9", "-mfb=64", "-md=32m", "-ms=on",  # 最小体积
            "-p" + password, "-mhe=on", "-y"  # 加密
        ]

        # 异步执行
        completed = await anyio.run_process(cmd, stdout=True, stderr=True)
    if completed.returncode != 0:
        raise RuntimeError(
            f"7z 失败({completed.returncode}): "
            f"{completed.stderr.decode(errors='ignore')}"
        )
    return archive_path
