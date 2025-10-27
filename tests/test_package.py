import os
from pathlib import Path
import pytest
import subprocess
from photo_bak.package import compress_files_fast



@pytest.fixture
def sample_files(tmp_path):
    """创建多个临时文件用于测试"""
    files = []
    for i in range(5):
        fpath = tmp_path / f"file_{i}.txt"
        with open(fpath, "wb") as f:
            f.write(os.urandom(1024 * 100))  # 每个文件100KB
        files.append(str(fpath))
    return files


def test_compress_files_fast(sample_files, tmp_path):
    """测试 compress_files_fast 函数"""
    output_dir = tmp_path / "output"
    password = "pytest123"

    result_files = compress_files_fast(sample_files, output_dir, password, volume_size_mb=1)

    # ✅ 验证至少生成一个分卷
    assert any(f.endswith(".7z.001") for f in result_files), "未生成分卷文件"

    # ✅ 验证所有生成文件确实存在
    for f in result_files:
        assert Path(f).exists(), f"文件不存在: {f}"

    # ✅ 验证可以解压成功
    first_part = [f for f in result_files if f.endswith(".7z.001")][0]
    extract_dir = tmp_path / "extracted"
    extract_dir.mkdir()
    cmd = ["7z", "x", first_part, f"-p{password}", f"-o{extract_dir}"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    assert result.returncode == 0, f"解压失败: {result.stderr}"

    # ✅ 验证解压出的文件数量与原始一致
    extracted_files = list(extract_dir.glob("*.txt"))
    assert len(extracted_files) == len(sample_files), "解压文件数量不一致"