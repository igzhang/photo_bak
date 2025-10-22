import tempfile
import pytest
import anyio
import subprocess
from pathlib import Path
from photo_bak.compress import compress_files_7z


@pytest.mark.asyncio
async def test_compress_files_7z():
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir = Path(tmpdir)

        # 准备 3 个测试文件
        files = [tmpdir / f"file{i}.txt" for i in range(1, 4)]
        for f in files:
            f.write_text(f"Content of {f.name}\n" * 100)

        archive = tmpdir / "bundle.7z"
        password = "test-pwd-123"

        # 执行压缩
        await compress_files_7z(files, archive, password)

        # 验证归档存在
        assert archive.exists()
        assert archive.stat().st_size > 0

        # 验证内容：用 7z l 列出归档
        list_cmd = ["7z", "l", str(archive), "-p" + password]
        proc = await anyio.run_process(list_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout = proc.stdout.decode()
        for f in files:
            assert f.name in stdout

        # 额外验证：解压到子目录，检查文件一致性
        extract_dir = tmpdir / "extracted"
        extract_dir.mkdir()
        extract_cmd = ["7z", "x", str(archive), f"-o{extract_dir}", "-p" + password, "-y"]
        await anyio.run_process(extract_cmd)

        for original in files:
            extracted = extract_dir / original.name
            assert extracted.read_text() == original.read_text()