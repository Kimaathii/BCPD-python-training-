"""
Module 19: Logging, Debugging & Reading and Writing Files — Progressive Exercises
Classroom Reference: Week 4 • Day 19 (Manual §22.8–22.10, §25.5–25.10)
Target: Python 3.10+ (Verified on Python 3.15.2)

Exercises:
- Level 1: Traceback Formatter & Exception Logger
- Level 2: Binary Tail Reader & Line/EOF Auditor
- Level 3: Directory Tree Pruner & Pattern Matcher
- Level 4: Lab 19.1 — Incremental Logged File Copier (.txt sync + copier.log + total bytes)
- Level 5: Day 19 Knowledge Check Verification (Questions 1–5)
"""

import glob
import io
import logging
import os
import shutil
import tempfile
import traceback
from pathlib import Path
from typing import Any, Callable, Dict, List, Tuple


# ==============================================================================
# Level 1: Traceback Extractor
# ==============================================================================
def capture_exception_summary(func: Callable[..., Any], *args: Any) -> Tuple[bool, str, str]:
    """
    Calls func(*args).
    - If no exception occurs: returns (True, '', '').
    - If an exception occurs: captures traceback via traceback.format_exc(),
      returns (False, exception_class_name, formatted_traceback_last_line).
    """
    try:
        func(*args)
        return True, "", ""
    except Exception as e:
        tb_text = traceback.format_exc().strip()
        last_line = tb_text.splitlines()[-1] if tb_text else ""
        return False, type(e).__name__, last_line


# ==============================================================================
# Level 2: Binary Tail Reader & EOF Line Auditor
# ==============================================================================
def read_last_n_bytes(file_path: str, n: int) -> bytes:
    """
    Opens file_path in binary mode ('rb'), seeks n bytes from the end
    (or reads entire file if n exceeds file size), and returns the bytes.
    """
    with open(file_path, "rb") as f:
        f.seek(0, 2)
        size = f.tell()
        offset = min(n, size)
        f.seek(-offset, 2)
        return f.read()


def audit_file_lines(file_path: str) -> Dict[str, int]:
    """
    Reads file_path strictly via f.readline() loop until EOF (''):
    Returns {'total_lines': ..., 'blank_lines': ..., 'non_empty_lines': ...}.
    """
    total = 0
    blank = 0
    non_empty = 0
    with open(file_path, "r", encoding="utf-8") as f:
        while line := f.readline():
            total += 1
            if line == "\n" or line.strip() == "":
                blank += 1
            else:
                non_empty += 1
    return {
        "total_lines": total,
        "blank_lines": blank,
        "non_empty_lines": non_empty,
    }


# ==============================================================================
# Level 3: Directory Tree Pruner & Pattern Matcher
# ==============================================================================
def find_files_pruned(root_dir: str, ext: str, skip_dirs: Tuple[str, ...] = (".git", "__pycache__")) -> List[str]:
    """
    Walks root_dir using os.walk(), mutates subfolders IN-PLACE to skip any folder
    whose name is in skip_dirs, and returns sorted relative paths of files ending with ext.
    """
    matched: List[str] = []
    for folder, subfolders, files in os.walk(root_dir):
        subfolders[:] = [d for d in subfolders if d not in skip_dirs]
        for fname in files:
            if fname.endswith(ext):
                rel = os.path.relpath(os.path.join(folder, fname), root_dir)
                matched.append(rel.replace(os.sep, "/"))
    return sorted(matched)


# ==============================================================================
# Level 4: Lab 19.1 — Incremental Logged File Copier
# ==============================================================================
def logged_txt_sync(src_dir: str, archive_dir: str, log_file: str) -> Dict[str, Any]:
    """
    Incremental file copier modeled on Lab 19.1 (sync.py):
    - Walks src_dir and copies ONLY '.txt' files into matching relative paths under archive_dir
      using shutil.copy2() when the destination doesn't exist or src has newer mtime.
    - Logs copied files at INFO level and skipped (up-to-date) files at WARNING level
      to log_file with timestamp format '%(asctime)s | %(levelname)s | %(message)s'.
    - Computes total_bytes across all '.txt' files in archive_dir using os.walk() + os.path.getsize().
    Returns dict: {'copied': int, 'skipped': int, 'total_archive_bytes': int}.
    """
    copied_count = 0
    skipped_count = 0

    logger = logging.getLogger(f"lab19_sync_{id(archive_dir)}")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    file_handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")
    file_handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
    logger.addHandler(file_handler)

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
        logger.removeHandler(file_handler)
        file_handler.close()

    total_bytes = 0
    for folder, _, files in os.walk(archive_dir):
        for name in files:
            total_bytes += os.path.getsize(os.path.join(folder, name))

    return {
        "copied": copied_count,
        "skipped": skipped_count,
        "total_archive_bytes": total_bytes,
    }


# ==============================================================================
# Level 5: Day 19 Classroom Knowledge Check (D19-15 / D19-16)
# ==============================================================================
def verify_day19_knowledge_check():
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "kc.txt"

        # Q1: readline() at EOF returns ''
        p.write_text("line1\n", encoding="utf-8")
        with open(p, "r", encoding="utf-8") as f:
            _ = f.readline()
            assert f.readline() == ""

        # Q2: writelines(["a", "b"]) does NOT add newlines
        p2 = Path(tmp) / "kc2.txt"
        with open(p2, "w", encoding="utf-8") as f:
            f.writelines(["a", "b"])
        assert p2.read_text(encoding="utf-8") == "ab"

        # Q3: after write("Hello") to a new file, tell() returns 5
        p3 = Path(tmp) / "kc3.txt"
        with open(p3, "w", encoding="utf-8") as f:
            f.write("Hello")
            assert f.tell() == 5

        # Q5: default root logging effective level is WARNING (30)
        assert logging.getLogger().getEffectiveLevel() == logging.WARNING


# ==============================================================================
# Self-Verification Tests
# ==============================================================================
def test_exercises():
    # Test Level 1
    ok, cls_name, _ = capture_exception_summary(lambda: 42)
    assert ok is True and cls_name == ""

    ok_err, cls_err, last = capture_exception_summary(lambda: {}["missing"])
    assert ok_err is False
    assert cls_err == "KeyError"
    assert last == "KeyError: 'missing'"

    # Test Level 2
    with tempfile.TemporaryDirectory() as tmp:
        fp = Path(tmp) / "data.txt"
        with open(fp, "w", encoding="utf-8", newline="\n") as f:
            f.write("Alpha\n\nOmega")
        assert read_last_n_bytes(str(fp), 5) == b"Omega"
        assert audit_file_lines(str(fp)) == {"total_lines": 3, "blank_lines": 1, "non_empty_lines": 2}

        # Test Level 3
        proj = Path(tmp) / "repo"
        (proj / "src").mkdir(parents=True)
        (proj / ".git").mkdir()
        (proj / "main.py").write_text("", encoding="utf-8")
        (proj / "src" / "app.py").write_text("", encoding="utf-8")
        (proj / ".git" / "hook.py").write_text("", encoding="utf-8")
        assert find_files_pruned(str(proj), ".py") == ["main.py", "src/app.py"]

        # Test Level 4 (Lab 19.1) with deterministic timestamps
        inbox = Path(tmp) / "inbox"
        archive = Path(tmp) / "archive"
        log_path = Path(tmp) / "copier.log"
        inbox.mkdir()
        f1 = inbox / "note1.txt"
        f2 = inbox / "skip.md"
        f1.write_text("Hello", encoding="utf-8")   # 5 bytes
        f2.write_text("Ignored", encoding="utf-8")

        # Set deterministic mtime = 1_700_000_000
        os.utime(f1, (1_700_000_000, 1_700_000_000))

        # First run copies note1.txt, ignores skip.md
        r1 = logged_txt_sync(str(inbox), str(archive), str(log_path))
        assert r1 == {"copied": 1, "skipped": 0, "total_archive_bytes": 5}
        assert "INFO | COPIED" in log_path.read_text(encoding="utf-8")

        # Second run with identical mtime skips note1.txt at WARNING level
        r2 = logged_txt_sync(str(inbox), str(archive), str(log_path))
        assert r2 == {"copied": 0, "skipped": 1, "total_archive_bytes": 5}
        assert "WARNING | SKIPPED" in log_path.read_text(encoding="utf-8")

    # Test Level 5
    verify_day19_knowledge_check()


if __name__ == "__main__":
    test_exercises()
    print("All Module 19 exercises & Lab 19.1 PASSED cleanly.")
