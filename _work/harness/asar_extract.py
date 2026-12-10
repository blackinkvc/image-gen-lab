"""从 Electron app.asar 中按需读出单个文件（不解包整个包）。

asar 布局：16 字节 pickle 头 + header JSON + 文件数据区。
header JSON 的每个叶子节点带 offset / size，offset 相对数据区起点（= 16 + headerSize）。
"""
import json
import os
import struct
import sys
from pathlib import Path

DEFAULT_ASAR = Path(os.environ["LOCALAPPDATA"]) / "Programs/Cherry Studio/resources/app.asar"


def load_index(asar: Path):
    with open(asar, "rb") as fh:
        head = fh.read(16)
        _, _, _, json_size = struct.unpack("<4I", head)
        fh.seek(16)
        header = json.loads(fh.read(json_size).decode("utf-8"))
    base = 16 + json_size
    return header, base


def lookup(header, path: str):
    node = header
    for part in path.strip("/").split("/"):
        node = node["files"][part]
    return node


def read_file(asar: Path, path: str, dest: Path | None = None) -> bytes:
    header, base = load_index(asar)
    meta = lookup(header, path)
    if "files" in meta:
        raise IsADirectoryError(path)
    with open(asar, "rb") as fh:
        fh.seek(base + int(meta["offset"]))
        data = fh.read(int(meta["size"]))
    if dest:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    return data


if __name__ == "__main__":
    asar = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_ASAR
    inner = sys.argv[2]
    out = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    data = read_file(asar, inner, out)
    if not out:
        sys.stdout.write(data.decode("utf-8", "replace"))
