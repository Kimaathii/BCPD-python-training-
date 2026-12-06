# Module 19: Logging, Debugging & Reading and Writing Files

> **BCPD Certified Python Developer Course — Cohort 2**  
> **Classroom Source:** Week 4 • Day 19 (`D19-02`–`D19-16`)  
> **Certification Domains:** Domain 5 · Debugging & Error Handling (`15%`) & Domain 6 · File Handling (`10%`)  
> **Student Manual Reference:** `§22.8–§22.10` & `§25.2–§25.10`  
> **Prerequisites:** Modules `09`, `17` (`os.path` basics), `18` (`try/except`)

---

## 1. Tracebacks: Reading & Capturing `[Course: D19-03 · Manual §22.8]`

When an unhandled exception stops execution, Python prints a **traceback**. Always read tracebacks **bottom-up**:
- **Bottom line:** Exact exception class name and error message (e.g. `KeyError: 'missing'`).
- **Lines above:** The call chain showing where the error started (`most recent call last`).

### Capturing Tracebacks Programmatically
- `sys.exc_info()` returns a 3-tuple `(exc_type, exc_value, traceback_obj)` for the currently handled exception (or `(None, None, None)` outside an `except` block).
- `traceback.format_exc()` returns the formatted multi-line traceback as a `str` (ideal for writing into log files).
- `traceback.print_exc()` prints the traceback directly to `sys.stderr` without halting the program.

```python
# ORIGINAL CLASSROOM CODE (tracebacks.py)
import sys
import traceback

def risky():
    return {}["missing"]

try:
    risky()
except KeyError:
    exc_type, exc, tb = sys.exc_info()
    print(exc_type.__name__)              # -> KeyError
    text = traceback.format_exc()
    print(text.splitlines()[0])           # -> Traceback (most recent call last):
    print(text.strip().splitlines()[-1])  # -> KeyError: 'missing'
```

---

## 2. Logging Levels & The `logging` Module `[Course: D19-04, D19-05 · Manual §22.9–22.10]`

Instead of ad-hoc `print()` calls (which cannot be toggled by severity or routed cleanly to files), production Python uses the standard `logging` module.

### Severity Levels & Default Threshold
| Level Name | Numeric Value | When to Use | Example Message |
|:---|:---:|:---|:---|
| `logging.DEBUG` | `10` | Detailed diagnostic internals | `"Parsed 120 rows"` |
| `logging.INFO` | `20` | Normal milestone confirmation | `"Server started on :8000"` |
| `logging.WARNING` | **`30`** *(Default Threshold)* | Unexpected condition, still running | `"Disk 85% full"` |
| `logging.ERROR` | `40` | A single operation failed | `"Payment failed for order 42"` |
| `logging.CRITICAL` | `50` | Severe error; app may abort | `"Database unreachable"` |

> [!IMPORTANT]
> **The Default Threshold Trap:** Because the default logging level is `WARNING (30)`, calling `logging.debug()` or `logging.info()` produces **zero output** unless you explicitly configure logging first!

### Configuring & Using Loggers
```python
# ORIGINAL CLASSROOM CODE (logging_demo.py)
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(name)s:%(message)s",
    stream=sys.stdout,
)
log = logging.getLogger("bank")

log.debug("hidden: below INFO")          # Ignored (10 < 20)
log.info("transfer started")             # -> INFO:bank:transfer started
log.warning("balance low: %d", 12)       # -> WARNING:bank:balance low: 12
```

### Key Logging Best Practices & Caveats
1. **`basicConfig(...)` One-Shot Rule:** Call `basicConfig()` once at program startup (accepts `level=`, `format=`, and `filename=` to write to disk). Subsequent calls do **nothing** silently unless `force=True` is passed (Python 3.8+).
2. **Per-Module Loggers:** Use `log = logging.getLogger(__name__)` so log records identify which module emitted them.
3. **`log.exception("msg")`:** Call inside an `except` block; it logs at `ERROR (40)` level and **automatically appends the active traceback**.
4. **Percent `%` Formatting vs f-strings:** Pass arguments lazily (`log.warning("balance low: %d", 12)`) so formatting work is skipped when the level is filtered out.

---

## 3. Interactive Debugging with `pdb` `[Course: D19-06 · Beyond the Manual]`

Run any script under the built-in Python Debugger via `python -m pdb script.py`, or insert `breakpoint()` directly inside code (Python 3.7+).

| Command | Short Form | Action |
|:---|:---:|:---|
| `list` | **`l`** | Show source code lines around the current execution pointer (`->`). |
| `next` | **`n`** | Execute current line, **stepping OVER** any function call. |
| `step` | **`s`** | Execute current line, **stepping INTO** the called function body. |
| `continue` | **`c`** | Resume normal execution until the next breakpoint or exit. |
| `p expr` / `pp expr` | **`p` / `pp`** | Print (or pretty-print) a Python expression in the current frame (`p total`). |
| `where` | **`w`** | Display the active call stack (most recent frame at bottom). |
| `quit` | **`q`** | Abort debugging session immediately (raises `bdb.BdbQuit`). |

> [!TIP]
> You can disable all `breakpoint()` calls in automated runs or production by setting environment variable `PYTHONBREAKPOINT=0`.

---

## 4. Text File Reading & Writing Mechanics `[Supplementary — Missing Slides D19-07, D19-08]`

*(Note: Class Slides 7–8 were not captured in the photo set, but their core rules are directly tested in Slide 15 Knowledge Check Questions 1–3.)*

1. **`f.readline()` EOF vs Blank Line:**
   - A line containing only a newline character (a blank line in the file) returns **`"\n"`** (truthy!).
   - Reaching **End-Of-File (EOF)** returns an **empty string `""`** (falsy!), *never* `None` and *never* `EOFError`.
   ```python
   while line := f.readline():  # Stops strictly on "" (EOF), NOT on blank lines "\n"
       process(line)
   ```
2. **`f.writelines(lines)` Does Not Add Newlines:**
   - Calling `f.writelines(["a", "b"])` writes `"ab"` concatenated together — Python does **not** insert `"\n"` between elements. You must pass `["a\n", "b\n"]`.
3. **Writing With `print(..., file=f)` `[Course: D19-02 Agenda §25.3]`:**
   - Unlike `f.write()` / `f.writelines()`, `print("row", 42, file=f)` converts non-strings automatically, inserts `sep=" "` between arguments, and appends `end="\n"` automatically.
4. **File Modes Recap:** See [Module 09 File I/O Matrix](../09-SUPPLEMENTARY-BRIDGES/README.md) for `'r'`, `'w'` (instant truncation), `'a'`, `'x'`, `'w+'`, `'rb'`.

---

## 5. `seek()` and `tell()`: The File Pointer `[Course: D19-09 · Manual §25.5]`

Python tracks a byte-offset cursor for every open file handle:
- `f.tell()`: Returns the current byte offset from the start of the stream (`int`). Writing `"Hello"` (5 ASCII bytes) to an empty file puts `f.tell()` at **`5`**.
- `f.seek(offset, whence=0)`: Moves the pointer:
  - `whence=0` *(default)*: Offset relative to **start** of file.
  - `whence=1`: Offset relative to **current** pointer position.
  - `whence=2`: Offset relative to **end** of file.

```python
# ORIGINAL CLASSROOM CODE (pointer.py)
with open("abc.txt", "w+", encoding="utf-8") as f:
    f.write("Hello, World")
    print(f.tell())             # -> 12
    f.seek(0)                   # back to the start
    print(f.read(5))            # -> Hello
    print(f.tell())             # -> 5
    f.seek(7)
    print(f.read())             # -> World

with open("abc.txt", "rb") as f:
    f.seek(-5, 2)               # 5 bytes before the end
    print(f.read())             # -> b'World'
    f.seek(-3, 1)               # 3 bytes back from current position
    print(f.read(2))            # -> b'rl'
```

> [!CAUTION]
> **Text-Mode `seek()` Limitation:** In text mode (`"r"`, `"w+"`), variable-width UTF-8 characters prevent O(1) byte arithmetic from arbitrary positions. Calling `f.seek(-5, 2)` or `f.seek(-3, 1)` with a non-zero offset in text mode raises `io.UnsupportedOperation: can't do nonzero end-relative seeks` (or `cur-relative seeks`). Always open in **binary mode (`"rb"`)** for relative backward/end seeks.

---

## 6. Directory Operations (`os` Module) `[Course: D19-10 · Manual §25.6]`

Builds on basic `os.path` coverage from [Module 17](../17-NUMPY-PACKAGES-AND-OS/README.md).

| Function | Action | Critical Exam Watch-Out |
|:---|:---|:---|
| `os.mkdir(p)` | Create single folder | Parent must exist (`FileNotFoundError`); fails if exists (`FileExistsError`). |
| `os.makedirs(p, exist_ok=True)` | Create nested directory tree | `exist_ok=True` suppresses `FileExistsError`. |
| `os.listdir(p)` | List entry names inside `p` | Returns **names only**, NOT full joined paths! Order is arbitrary. |
| `os.rename(src, dst)` | Rename or move path | Overwrite behavior differs on Windows (`FileExistsError` if `dst` exists); use **`os.replace(src, dst)`** for atomic cross-OS overwrite! |
| `os.remove(p)` / `os.unlink(p)` | Delete a file | Permanent OS deletion (no recycle bin!). |
| `os.rmdir(p)` | Delete an **empty** directory | Raises `OSError` if the folder is not empty. |
| `os.removedirs(p)` | Delete nested empty dirs bottom-up | Stops silently at the first non-empty parent directory. |

---

## 7. Walking a Directory Tree (`os.walk` vs `Path.rglob`) `[Course: D19-11 · Manual §25.7]`

`os.walk(top)` traverses directories top-down, yielding a 3-tuple `(folder, subfolders, files)` at each directory:

```python
# ORIGINAL CLASSROOM CODE (walk.py)
import os

os.makedirs("project/src/utils", exist_ok=True)
for name in ["project/readme.md", "project/src/app.py",
             "project/src/utils/helpers.py"]:
    open(name, "w").close()

for folder, subfolders, files in os.walk("project"):
    pad = "  " * folder.count(os.sep)
    print(pad + os.path.basename(folder) + "/", sorted(files))
# -> project/ ['readme.md']
# ->   src/ ['app.py']
# ->     utils/ ['helpers.py']
```

### Pruning & `pathlib` Alternative
- **Pruning the Walk:** Because `os.walk()` traverses top-down (`topdown=True`), removing entries from `subfolders` **in-place** prevents `os.walk` from descending into them:
  ```python
  # CORRECT (in-place mutation):
  subfolders[:] = [d for d in subfolders if d not in {".git", "__pycache__"}]
  # WRONG (rebinding local variable does NOTHING to the walk):
  # subfolders = [d for d in subfolders if d != ".git"]
  ```
- **Modern Alternative:** `list(Path("project").rglob("*.py"))` recursively finds matching `Path` objects without manual `os.walk` loops.

---

## 8. High-Level File Operations (`shutil`) `[Course: D19-12 · Manual §25.8]`

| Function | Behavior | Notes |
|:---|:---|:---|
| `shutil.copy(src, dst)` | Copies file contents and permissions | Does **not** preserve modification timestamps (`mtime`). |
| `shutil.copy2(src, dst)` | Copies contents + **full metadata & timestamps** | Required whenever preserving `getmtime()` matters (e.g. incremental backups). |
| `shutil.copytree(src, dst)` | Recursively copies entire folder tree | Pass `dirs_exist_ok=True` (Python 3.8+) to allow merging into existing destination. |
| `shutil.move(src, dst)` | Moves file or directory tree | Works across different drives/filesystems (where `os.rename` fails). |
| `shutil.rmtree(path)` | Recursively deletes folder and ALL contents | **No undo / no trash bin** — irreversible deletion. |
| `shutil.disk_usage(path)` | Returns `(total, used, free)` byte named tuple | Useful for storage health checks before archiving. |
| `shutil.make_archive(base, fmt, root)` | Creates `.zip`, `.tar`, `.gztar` archives | e.g. `shutil.make_archive("backup", "zip", "src_dir")`. |

```python
# ORIGINAL CLASSROOM CODE (shutil_demo.py)
import shutil
from pathlib import Path

Path("src_dir").mkdir(exist_ok=True)
Path("src_dir/a.txt").write_text("A")
shutil.copy("src_dir/a.txt", "src_dir/b.txt")
shutil.copytree("src_dir", "backup", dirs_exist_ok=True)
shutil.move("backup/b.txt", "src_dir/c.txt")
print(sorted(p.name for p in Path("src_dir").iterdir()))
# -> ['a.txt', 'b.txt', 'c.txt']
shutil.rmtree("backup")
print(Path("backup").exists())  # -> False
```

---

## 9. Pattern Matching (`glob`) `[Course: D19-13 · Manual §25.9]`

Shell-style wildcard matching (note: glob wildcards are **NOT** full regex syntax):
- `*`: Matches zero or more characters in a path segment.
- `?`: Matches **exactly one** character.
- `[abc]`: Matches any single character listed inside brackets.
- `**/*.py` with `recursive=True`: Matches recursively across all subdirectories.

```python
# ORIGINAL CLASSROOM CODE (glob_demo.py)
import glob
from pathlib import Path

for name in ["r1.csv", "r2.csv", "r10.csv", "notes.txt"]:
    Path(name).write_text("x")

print(sorted(glob.glob("r?.csv")))           # -> ['r1.csv', 'r2.csv'] (r10 has 2 chars!)
print(sorted(glob.glob("r*.csv")))           # -> ['r1.csv', 'r10.csv', 'r2.csv']
print(sorted(glob.glob("[n]*")))             # -> ['notes.txt']
print(len(list(Path(".").glob("*.csv"))))    # -> 3
```

> [!WARNING]
> **Unsorted Glob Trap:** `glob.glob()` and `Path.glob()` return matches in **arbitrary OS directory order**, which differs between Windows, Linux, and macOS. Always wrap results in `sorted(...)` for deterministic behavior.

---

## 10. Lab 19.1 — Logged File Copier `[Course: D19-14 · Manual §25.10]`

### Objectives
Build an incremental directory copier extending `sync.py`:
1. Copy every `.txt` file from `inbox/` to `archive/YYYY-MM-DD/` using **`shutil.copy2`** (preserving timestamps) only if missing or newer.
2. Log each copied file at **`INFO`** and each skipped (unchanged) file at **`WARNING`** to `copier.log` with a timestamp format (`%(asctime)s`).
3. Report total bytes copied across the destination using `os.path.getsize` and `os.walk`.
4. Practice placing `breakpoint()` before the copy loop and stepping with `n`, `p`, and `c`.

---

## 11. Day 19 Knowledge Check & Solutions `[Course: D19-15, D19-16]`

| # | Question | Correct Answer | Why (Exam Explanation) |
|:---:|:---|:---:|:---|
| **1** | What does `f.readline()` return at the end of a file? | **C · `''`** | An empty string `''` strictly signals EOF; an empty blank line inside the file returns `'\n'`. Never returns `None` or raises `EOFError`. |
| **2** | Does `f.writelines(["a", "b"])` add newlines? | **B · No** | `writelines()` writes each string sequentially verbatim (`"ab"`); newlines must be included manually in each string. |
| **3** | After `f.write("Hello")` to a new file, what does `f.tell()` return? | **C · `5`** | The pointer advances past the 5 bytes/characters just written to offset `5`. |
| **4** | In `pdb`, which command steps **INTO** a function call? | **C · `s`** | `n` (`next`) steps OVER calls; `s` (`step`) enters the called function frame. (`c` continues, `q` quits). |
| **5** | What is the default logging threshold? | **C · `WARNING`** | `logging` ignores `DEBUG (10)` and `INFO (20)` until explicitly reconfigured (`WARNING = 30`). |
