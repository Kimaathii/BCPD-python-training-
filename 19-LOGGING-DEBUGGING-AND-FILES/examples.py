"""
Module 19: Logging, Debugging & Reading and Writing Files — Executable Examples
Classroom Reference: Week 4 • Day 19 (Manual §22.8–22.10, §25.5–25.10)
Target: Python 3.10+ (Verified on Python 3.15.2)

Hardening Guarantees:
- Runs all filesystem operations inside isolated tempfile.TemporaryDirectory()
- Zero global mutation of Python root logger (uses isolated named logger + handler teardown)
- Non-blocking pdb verification via scripted stdin/stdout
- Clean file handle closure on Windows before directory cleanup
"""

import glob
import io
import logging
import os
import pdb
import shutil
import sys
import tempfile
import traceback
from pathlib import Path


# ==============================================================================
# 1. Tracebacks: Reading & Capturing [Course: D19-03 · Manual §22.8]
# ==============================================================================

def demo_tracebacks():
    def risky():
        return {}["missing"]

    try:
        risky()
    except KeyError:
        exc_type, exc, tb = sys.exc_info()
        assert exc_type is KeyError
        assert exc_type.__name__ == "KeyError"
        assert tb is not None

        text = traceback.format_exc()
        lines = text.strip().splitlines()
        assert lines[0] == "Traceback (most recent call last):"
        assert lines[-1] == "KeyError: 'missing'"


# ==============================================================================
# 2. Logging Levels & Isolated Logger Mechanics [Course: D19-04, D19-05]
# ==============================================================================

def demo_logging_levels_and_formatting():
    # Numeric threshold values taught in D19-04
    assert logging.DEBUG == 10
    assert logging.INFO == 20
    assert logging.WARNING == 30
    assert logging.ERROR == 40
    assert logging.CRITICAL == 50

    # Isolated logger avoids mutating global root logger inside test_all.py
    stream = io.StringIO()
    log = logging.getLogger("bcpd_mod19_bank_demo")
    log.setLevel(logging.INFO)
    log.propagate = False
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(levelname)s:%(name)s:%(message)s"))
    log.addHandler(handler)

    try:
        log.debug("hidden: below INFO")
        log.info("transfer started")
        log.warning("balance low: %d", 12)

        try:
            _ = 1 / 0
        except ZeroDivisionError:
            log.exception("division failed")
    finally:
        log.removeHandler(handler)
        handler.close()

    output_lines = stream.getvalue().strip().splitlines()
    assert output_lines[0] == "INFO:bcpd_mod19_bank_demo:transfer started"
    assert output_lines[1] == "WARNING:bcpd_mod19_bank_demo:balance low: 12"
    assert output_lines[2] == "ERROR:bcpd_mod19_bank_demo:division failed"
    assert any("ZeroDivisionError" in ln for ln in output_lines)


# ==============================================================================
# 3. Non-Blocking pdb Inspection [Course: D19-06 · Beyond Manual]
# ==============================================================================

def demo_pdb_scripted_session():
    def compute_sum(a: int, b: int) -> int:
        total = a + b
        return total

    # Feed pdb commands 'n' (next), 'p total' (print), 'c' (continue) via StringIO
    fake_in = io.StringIO("n\np total\nc\n")
    fake_out = io.StringIO()
    dbg = pdb.Pdb(stdin=fake_in, stdout=fake_out)
    result = dbg.runcall(compute_sum, 15, 27)
    assert result == 42
    assert "42" in fake_out.getvalue()


# ==============================================================================
# 4. File Pointer: seek(), tell(), readline(), writelines() [D19-09, D19-15]
# ==============================================================================

def demo_file_pointer_and_text_mechanics():
    with tempfile.TemporaryDirectory() as tmp:
        abc_path = Path(tmp) / "abc.txt"

        # Classroom pointer.py
        with open(abc_path, "w+", encoding="utf-8") as f:
            f.write("Hello, World")
            assert f.tell() == 12
            f.seek(0)
            assert f.read(5) == "Hello"
            assert f.tell() == 5
            f.seek(7)
            assert f.read() == "World"

        # Binary mode relative seeks (whence=2 end, whence=1 current)
        with open(abc_path, "rb") as f:
            f.seek(-5, 2)
            assert f.read() == b"World"
            f.seek(-3, 1)
            assert f.read(2) == b"rl"

        # Text mode non-zero relative seek raises UnsupportedOperation
        with open(abc_path, "r", encoding="utf-8") as f:
            try:
                f.seek(-5, 2)
                assert False, "Expected io.UnsupportedOperation"
            except io.UnsupportedOperation:
                pass

        # Missing D19-07/08 concepts tested in Knowledge Check D19-15:
        # 1. writelines does NOT add newlines
        wl_path = Path(tmp) / "wl.txt"
        with open(wl_path, "w", encoding="utf-8") as f:
            f.writelines(["a", "b"])
        assert wl_path.read_text(encoding="utf-8") == "ab"

        # 2. readline() distinguishes blank line '\n' vs EOF ''
        rl_path = Path(tmp) / "rl.txt"
        with open(rl_path, "w", encoding="utf-8", newline="\n") as f:
            f.write("first\n\nlast")
        with open(rl_path, "r", encoding="utf-8") as f:
            assert f.readline() == "first\n"
            assert f.readline() == "\n"     # Blank line is truthy!
            assert f.readline() == "last"
            assert f.readline() == ""       # EOF is empty string!

        # 3. print(..., file=f) converts non-strings and appends newline (§25.3)
        pf_path = Path(tmp) / "print_file.txt"
        with open(pf_path, "w", encoding="utf-8", newline="\n") as f:
            print("score", 95, file=f)
        assert pf_path.read_text(encoding="utf-8") == "score 95\n"


# ==============================================================================
# 5. Directory Operations, os.walk, shutil & glob [Course: D19-10 to D19-13]
# ==============================================================================

def demo_directories_walk_shutil_glob():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        # Directory ops (mkdir, makedirs, listdir, replace, rmdir)
        d1 = root / "single"
        os.mkdir(d1)
        assert d1.is_dir()
        try:
            os.mkdir(d1)
            assert False
        except FileExistsError:
            pass

        nested = root / "a" / "b"
        os.makedirs(nested, exist_ok=True)
        (nested / "item.txt").write_text("hi", encoding="utf-8")
        assert os.listdir(nested) == ["item.txt"]  # Names only, not full paths

        # os.rmdir fails if directory is non-empty
        try:
            os.rmdir(nested)
            assert False
        except OSError:
            pass

        # Classroom walk.py with in-place pruning
        proj = root / "project"
        os.makedirs(proj / "src" / "utils", exist_ok=True)
        os.makedirs(proj / ".git", exist_ok=True)
        for rel in ["readme.md", "src/app.py", "src/utils/helpers.py", ".git/config"]:
            (proj / rel).write_text("", encoding="utf-8")

        walked = []
        for folder, subfolders, files in os.walk(proj):
            # In-place prune .git so we never descend into it
            if ".git" in subfolders:
                subfolders.remove(".git")
            walked.append((os.path.basename(folder), sorted(files)))

        assert walked == [
            ("project", ["readme.md"]),
            ("src", ["app.py"]),
            ("utils", ["helpers.py"]),
        ]
        # pathlib rglob alternative
        py_files = sorted(p.name for p in proj.rglob("*.py"))
        assert py_files == ["app.py", "helpers.py"]

        # Classroom shutil_demo.py
        src_dir = root / "src_dir"
        backup_dir = root / "backup"
        src_dir.mkdir(exist_ok=True)
        (src_dir / "a.txt").write_text("A", encoding="utf-8")
        shutil.copy(src_dir / "a.txt", src_dir / "b.txt")
        shutil.copytree(src_dir, backup_dir, dirs_exist_ok=True)
        shutil.move(str(backup_dir / "b.txt"), str(src_dir / "c.txt"))
        assert sorted(p.name for p in src_dir.iterdir()) == ["a.txt", "b.txt", "c.txt"]
        shutil.rmtree(backup_dir)
        assert not backup_dir.exists()

        # Classroom glob_demo.py
        g_dir = root / "glob_box"
        g_dir.mkdir()
        for name in ["r1.csv", "r2.csv", "r10.csv", "notes.txt"]:
            (g_dir / name).write_text("x", encoding="utf-8")

        assert sorted(Path(p).name for p in glob.glob(str(g_dir / "r?.csv"))) == ["r1.csv", "r2.csv"]
        assert sorted(Path(p).name for p in glob.glob(str(g_dir / "r*.csv"))) == ["r1.csv", "r10.csv", "r2.csv"]
        assert sorted(Path(p).name for p in glob.glob(str(g_dir / "[n]*"))) == ["notes.txt"]
        assert len(list(g_dir.glob("*.csv"))) == 3


def main():
    print("Running Module 19: Logging, Debugging & Files Executable Examples...")
    demo_tracebacks()
    demo_logging_levels_and_formatting()
    demo_pdb_scripted_session()
    demo_file_pointer_and_text_mechanics()
    demo_directories_walk_shutil_glob()
    print("All Module 19 examples executed successfully!")


if __name__ == "__main__":
    main()
