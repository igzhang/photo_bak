import subprocess
import datetime
import tempfile
from pathlib import Path
import shlex
import os


def compress_files_fast(file_paths, output_dir, password, volume_size_mb=500):
    """
    使用7z打包多个文件（不压缩），并加密、分卷。
    支持几万个文件（通过list文件方式）。

    参数：
        file_paths (list[str]): 要打包的文件路径列表。
        output_dir (str): 输出目录。
        password (str): 压缩包密码。
        volume_size_mb (int): 每个分卷大小（默认500MB）。

    返回：
        list[str]: 生成的压缩分卷文件路径。
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # 时间戳命名：20251027_1635.7z
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M")
    output_name = f"{timestamp}.7z"
    output_path = output_dir / output_name

    # 创建一个临时文件列表
    with tempfile.NamedTemporaryFile(mode="w", delete=False, encoding="utf-8") as list_file:
        for path in file_paths:
            if not os.path.exists(path):
                print(f"warning: {path} not found!")
                continue
            list_file.write(f"{path}\n")
        list_path = list_file.name

    # 构造7z命令（不压缩，采用存储模式）
    cmd = [
        "7z", "a", str(output_path),           # 添加文件
        f"@{list_path}",                      # 从list文件读取文件列表
        "-p" + password,                      # 设置密码
        "-mhe=on",                            # 加密文件名
        "-mx=0",                              # 不压缩（只打包）
        f"-v{volume_size_mb}m"                # 分卷大小
    ]

    print(f"执行命令: {' '.join(shlex.quote(x) for x in cmd)}")

    # 执行命令
    result = subprocess.run(cmd, capture_output=True, text=True)

    # 删除临时文件列表
    Path(list_path).unlink(missing_ok=True)

    if result.returncode != 0:
        print("❌ 压缩失败:\n", result.stderr)
        raise RuntimeError("7z打包失败")

    # 收集输出文件（分卷）
    output_files = sorted(output_dir.glob(f"{timestamp}.7z*"))
    return [str(f) for f in output_files]
