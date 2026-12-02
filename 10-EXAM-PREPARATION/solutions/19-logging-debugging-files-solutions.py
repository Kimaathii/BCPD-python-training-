"""
Module 19 Reference Solutions: Logging, Debugging & Reading and Writing Files
Classroom Reference: Week 4 • Day 19 (Manual §22.8–22.10, §25.5–25.10)
Target: Python 3.10+ (Verified on Python 3.15.2)
"""

import logging
import os
import shutil
import tempfile
import traceback
from pathlib import Path
from typing import Any, Callable, Dict, List, Tuple


def capture_exception_summary_solution(func: Callable[..., Any], *args: Any) -> Tuple[bool, str, str]:
    try:
        func(*args)
        return True, "", ""
    except Exception as e:
        tb_text = traceback.format_exc().strip()
        last_line = tb_text.splitlines()[-1] if tb_text else ""
        return False, type(e).__name__, last_line


def read_last_n_bytes_solution(file_path: str, n: int) -> bytes:
    with open(file_path, "rb") as f:
        f.seek(0, 2)
        offset = min(n, f.tell())
        f.seek(-offset, 2)
        return f.read()


def find_files_pruned_solution(root_dir: str, ext: str, skip_dirs: Tuple[str, ...] = (".git", "__pycache__")) -> List[str]:
    matched: List[str] = []
    for folder, subfolders, files in os.walk(root_dir):
        subfolders[:] = [d for d in subfolders if d not in skip_dirs]
        for fname in files:
            if fname.endswith(ext):
                rel = os.path.relpath(os.path.join(folder, fname), root_dir)
                matched.append(rel.replace(os.sep, "/"))
    return sorted(matched)


def logged_txt_sync_solution(src_dir: str, archive_dir: str, log_file: str) -> Dict[str, Any]:
    copied_count = 0
    skipped_count = 0

    logger = logging.getLogger(f"sol19_sync_{id(archive_dir)}")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
    logger.addHandler(handler)

    try:
        for folder, _, files in os.walk(src_dir):
            rel = os.path.relpath(folder, src_dir)
            target_dir = archive_dir if rel == "." else os.path.join(archive_dir, rel)
            os.makedirs(target_dir, exist_ok=True)
            for name in sorted(files):
                if not name.endswith(".txt"):
                    continue
                s = os.path.join(folder, name)
                d = os.path.join(target_dir, name)
                if not os.path.exists(d) or os.path.getmtime(s) > os.path.getmtime(d):
                    shutil.copy2(s, d)
                    logger.info("COPIED %s", d)
                    copied_count += 1
                else:
                    logger.warning("SKIPPED %s", d)
                    skipped_count += 1
    finally:
        logger.removeHandler(handler)
        handler.close()

    total_bytes = 0
    for folder, _, files in os.walk(archive_dir):
        for name in files:
            total_bytes += os.path.getsize(os.path.join(folder, name))

    return {"copied": copied_count, "skipped": skipped_count, "total_archive_bytes": total_bytes}


def main():
    ok, cls, last = capture_exception_summary_solution(int, "bad")
    assert ok is False and cls == "ValueError" and "ValueError" in last

    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "sample.bin"
        f.write_bytes(b"ABCDEF")
        assert read_last_n_bytes_solution(str(f), 3) == b"DEF"

        src = Path(tmp) / "in"
        dst = Path(tmp) / "out"
        log_f = Path(tmp) / "sync.log"
        src.mkdir()
        txt = src / "log.txt"
        txt.write_text("1234", encoding="utf-8")
        os.utime(txt, (1_700_000_000, 1_700_000_000))
        res = logged_txt_sync_solution(str(src), str(dst), str(log_f))
        assert res == {"copied": 1, "skipped": 0, "total_archive_bytes": 4}

    print("Module 19 solutions self-test PASSED.")


if __name__ == "__main__":
    main()
