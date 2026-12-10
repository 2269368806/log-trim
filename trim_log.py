#!/usr/bin/env python3
"""把太大的日志收成最后 N 行，原文件先改名留下。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def tail(path: Path, lines: int) -> str:
    data = path.read_bytes()
    text = data.decode("utf-8", errors="replace")
    kept = text.splitlines()[-lines:]
    return "\n".join(kept) + ("\n" if kept else "")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="日志只留最后 N 行。原文件会改名，不直接删。")
    parser.add_argument("file", type=Path)
    parser.add_argument("--lines", type=int, default=2000)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args(argv)
    path = args.file.expanduser().resolve()
    if not path.is_file():
        print(f"文件不存在：{path}", file=sys.stderr)
        return 2
    if args.lines < 1:
        print("行数至少是 1。", file=sys.stderr)
        return 2
    size = path.stat().st_size
    text = path.read_text(encoding="utf-8", errors="replace")
    total = len(text.splitlines())
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"{path.name}  {total} 行，{size} 字节。")
    if total <= args.lines:
        print(f"没有超过 {args.lines} 行，不动。")
        return 0
    backup = path.with_name(path.name + ".full")
    if backup.exists():
        print(f"旁边已经有 {backup.name}，为了不盖住上一份，停下了。", file=sys.stderr)
        return 2
    print(f"将留下最后 {args.lines} 行，原文件改名为 {backup.name}。")
    if not args.apply:
        print("还没动。确认后加 --apply。")
        return 0
    kept = tail(path, args.lines)
    path.rename(backup)
    path.write_text(kept, encoding="utf-8")
    print(f"已写回 {path.name}。完整日志在 {backup.name}。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
