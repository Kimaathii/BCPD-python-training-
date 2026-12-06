# Day 19 & Day 20 Classroom Screenshot Inventory & Verbatim Extractions

> **Course:** BCPD — Certified Python Developer Course (Cohort 2)  
> **Capture Batch Dates:** Wednesday 2 Dec 2026 (`17` files) + Sunday 6 Dec 2026 (`D19-02` Slide 2 capture)  
> **Sessions Covered:**  
> - **Week 4 • Day 19:** *Logging, Debugging & Reading and Writing Files* (`13` slides captured: `D19-02`–`D19-06`, `D19-09`–`D19-16`)  
> - **Week 4 • Day 20:** *CSV, JSON, Binary Files & Pickle* — **Wednesday 2 Dec 2026** (`5` slides captured: `D20-01`–`D20-05`)  
> **Exam Domains:** Domain 5 · Debugging & Error Handling (`15%`) & Domain 6 · File Handling (`10%`)  
> **Student Manual Mapping:** Day 19 (`§22.8–§22.10`, `§25.5–§25.10`) & Day 20 (`Days 26, 27 & 28 · §26.1–§28.3`)

---

## 1. Master Slide Index & Provenance Cross-Reference

### Deck A — Week 4 • Day 19 (`19-LOGGING-DEBUGGING-AND-FILES`)

| Slide Tag | Source File | MD5 Hash (Prefix) | Slide # | Title & Manual Ref | Core Code / Feature Extracted |
|:---|:---|:---:|:---:|:---|:---|
| *(Missing)* | *Not captured* | — | `1` | Day 19 Title Slide *(inferred missing)* | Session cover |
| `[Course: D19-02]` | `WhatsApp Image 2026-12-02 at 21.06.52.jpeg` | `ABA655DD` | `2` | Today's objectives & agenda (`§22.8–25.9`, `Lab 19.1`) | 5 objectives, 12-item agenda (confirms `§25.3` includes `print(file=)`) |
| `[Course: D19-03]` | `WhatsApp Image 2026-12-02 at 09.17.41.jpeg` | `F3A97FCD` | `3` | Tracebacks: reading & capturing (`§22.8`) | `tracebacks.py`: `sys.exc_info()`, `traceback.format_exc()`, `print_exc()` |
| `[Course: D19-04]` | `WhatsApp Image 2026-12-02 at 09.17.41y.jpeg` | `08534445` | `4` | Logging levels (`§22.9`) | `DEBUG=10`, `INFO=20`, `WARNING=30` (default), `ERROR=40`, `CRITICAL=50` |
| `[Course: D19-05]` | `WhatsApp Image 2026-12-02 at 09.17.42.jpeg` | `B80E795A` | `5` | Using the logging module (`§22.9–22.10`) | `logging_demo.py`: `basicConfig()`, `getLogger("bank")`, `log.exception()` |
| `[Course: D19-06]` | `WhatsApp Image 2026-12-02 at 09.17.42y.jpeg` | `E7D9925B` | `6` | Debugging with `pdb` (`Beyond Manual`) | `l`, `n`, `s`, `c`, `p`/`pp`, `w`, `q`, `python -m pdb script.py` |
| *(Missing)* | *Not captured* | — | `7–8` | Text File I/O Basics *(reconstructed `[Supplementary]`)* | `open()`, `readline()` EOF `''` vs `'\n'`, `writelines()` (referenced in `D19-15`) |
| `[Course: D19-09]` | `WhatsApp Image 2026-12-02 at 09.17.42e.jpeg` | `91776254` | `9` | `seek()` and `tell()`: the file pointer (`§25.5`) | `pointer.py`: `"w+"` seek/tell, `"rb"` relative `whence=1, 2` |
| `[Course: D19-10]` | `WhatsApp Image 2026-12-02 at 09.17.43.jpeg` | `95AB82E7` | `10` | Directory operations (`§25.6`) | `os.mkdir`, `makedirs`, `listdir`, `rename`/`replace`, `remove`/`unlink`, `rmdir`, `removedirs` |
| `[Course: D19-11]` | `WhatsApp Image 2026-12-02 at 19.57.42.jpeg` | `B3EF8619` | `11` | Walking a directory tree (`§25.7`) | `walk.py`: `os.walk()`, in-place pruning `subfolders`, `Path.rglob("*.py")` |
| `[Course: D19-12]` | `WhatsApp Image 2026-12-02 at 19.57.43.jpeg` | `3E34ECA8` | `12` | `shutil`: high-level file operations (`§25.8`) | `shutil_demo.py`: `copy`, `copy2`, `copytree`, `move`, `rmtree`, `disk_usage`, `make_archive` |
| `[Course: D19-13]` | `WhatsApp Image 2026-12-02 at 19.57.43u.jpeg` | `7D6D2749` | `13` | `glob`: finding files by pattern (`§25.9`) | `glob_demo.py`: `*`, `?`, `[abc]`, `**/*.py` `recursive=True`, `sorted()`, `Path.glob()` |
| `[Course: D19-14]` | `WhatsApp Image 2026-12-02 at 19.57.43l.jpeg` | `419142EA` | `14` | Lab 19.1 — Logged file copier (`§25.10`) | `sync.py`: `os.walk`, `getmtime`, `shutil.copy2`, `copier.log`, `getsize`, `breakpoint()` |
| `[Course: D19-15]` | `WhatsApp Image 2026-12-02 at 19.57.43w.jpeg` | `2EFF4BE4` | `15` | Knowledge check (5 questions) | `readline()`, `writelines()`, `tell()`, `pdb s`, default logging threshold |
| `[Course: D19-16]` | `WhatsApp Image 2026-12-02 at 19.57.43s.jpeg` | `84E7B6B1` | `16` | Answers & explanations | Verified key: `1:C('')`, `2:B(No)`, `3:C(5)`, `4:C(s)`, `5:C(WARNING)` |

---

### Deck B — Week 4 • Day 20 (`20-CSV-JSON-BINARY-AND-PICKLE`)

| Slide Tag | Source File | MD5 Hash (Prefix) | Slide # | Title & Manual Ref | Core Code / Feature Extracted |
|:---|:---|:---:|:---:|:---|:---|
| `[Course: D20-01]` | `WhatsApp Image 2026-12-02 at 19.57.43f.jpeg` | `B3748C03` | `1` | Title: CSV, JSON, Binary Files & Pickle (`§26.1–28.3`) | `day20.py`: `csv.DictReader` + `json.dumps(rows, indent=2)` |
| `[Course: D20-02]` | `WhatsApp Image 2026-12-02 at 19.57.44.jpeg` | `11142FFF` | `2` | Today's objectives & agenda (`§26.1–28.2`, `Lab 20.1`) | 5 objectives & 12-item roadmap covering CSV, JSON, `struct`, `pickle`, `gzip`/`zipfile` |
| `[Course: D20-03]` | `WhatsApp Image 2026-12-02 at 19.57.44ert.jpeg` | `67E0CAD3` | `3` | CSV: `csv.reader` & `csv.writer` (`§26.1–26.2`) | `csv_basics.py`: `newline=""`, `writerow`/`writerows`, quoting commas, custom `delimiter` |
| `[Course: D20-04]` | `WhatsApp Image 2026-12-02 at 19.57.44ase.jpeg` | `2F544E6B` | `4` | `csv.DictReader` & `csv.DictWriter` (`§27.1`) | `csv_dicts.py`: `fieldnames`, `writeheader()`, `extrasaction="ignore"` vs `ValueError` |
| `[Course: D20-05]` | `WhatsApp Image 2026-12-02 at 19.57.44se.jpeg` | `0940028D` | `5` | Advanced CSV: big files, dialects & validation (`§27.1`) | `csv_plus.py`: `register_dialect()`, quoting modes, `io.StringIO`, row validation |
| *(Pending)* | *Awaiting upload* | — | `6+` | JSON, `struct`, `pickle`, `gzip`/`zipfile`, `Lab 20.1` | Listed on `D20-02` agenda; staged cleanly for next capture batch |

---

## 2. Verbatim Code Transcriptions

### `D19-03`: `tracebacks.py` (`Manual §22.8`)
```python
import sys
import traceback

def risky():
    return {}["missing"]

try:
    risky()
except KeyError:
    exc_type, exc, tb = sys.exc_info()
    print(exc_type.__name__)           # -> KeyError
    text = traceback.format_exc()
    print(text.splitlines()[0])
    # -> Traceback (most recent call last):
    print(text.strip().splitlines()[-1])
    # -> KeyError: 'missing'
```

### `D19-05`: `logging_demo.py` (`Manual §22.9–22.10`)
```python
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(name)s:%(message)s",
    stream=sys.stdout,
)
log = logging.getLogger("bank")

log.debug("hidden: below INFO")
log.info("transfer started")
log.warning("balance low: %d", 12)
# -> INFO:bank:transfer started
# -> WARNING:bank:balance low: 12
```

### `D19-09`: `pointer.py` (`Manual §25.5`)
```python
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
    f.seek(-3, 1)               # 3 back from the current position
    print(f.read(2))            # -> b'rl'
```

### `D19-11`: `walk.py` (`Manual §25.7`)
```python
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

### `D19-12`: `shutil_demo.py` (`Manual §25.8`)
```python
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
print(Path("backup").exists())   # -> False
```

### `D19-13`: `glob_demo.py` (`Manual §25.9`)
```python
import glob
from pathlib import Path

for name in ["r1.csv", "r2.csv", "r10.csv", "notes.txt"]:
    Path(name).write_text("x")

print(sorted(glob.glob("r?.csv")))
# -> ['r1.csv', 'r2.csv']
print(sorted(glob.glob("r*.csv")))
# -> ['r1.csv', 'r10.csv', 'r2.csv']
print(sorted(glob.glob("[n]*")))      # -> ['notes.txt']
print(len(list(Path(".").glob("*.csv"))))  # -> 3
```

### `D19-14`: `sync.py` — Lab 19.1 Starter (`Manual §25.10`)
```python
import os
import shutil

def newer(a, b):
    return os.path.getmtime(a) > os.path.getmtime(b)

def sync(src, dst):
    for folder, _, files in os.walk(src):
        rel = os.path.relpath(folder, src)
        target = os.path.join(dst, rel)
        os.makedirs(target, exist_ok=True)
        for name in files:
            s = os.path.join(folder, name)
            d = os.path.join(target, name)
            if not os.path.exists(d) or newer(s, d):
                shutil.copy2(s, d)
                print("copied", d)
```

### `D20-01`: `day20.py`
```python
import csv, json
with open("scores.csv", newline="") as f:
    rows = list(csv.DictReader(f))
print(json.dumps(rows, indent=2))
```

### `D20-03`: `csv_basics.py` (`Manual §26.1–26.2`)
```python
import csv

rows = [["name", "city", "score"],
        ["Ada", "Lagos", 91],
        ["Bo", "Abuja, FCT", 78]]
with open("scores.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

with open("scores.csv", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    for name, city, score in reader:
        print(name, city, int(score) + 1)
# -> Ada Lagos 92
# -> Bo Abuja, FCT 79
raw = open("scores.csv").read()
print(raw.splitlines()[2])      # -> Bo,"Abuja, FCT",78
```

### `D20-04`: `csv_dicts.py` (`Manual §27.1`)
```python
import csv

people = [{"name": "Ada", "age": 36}, {"name": "Bo", "age": 25}]
with open("people.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["name", "age"])
    w.writeheader()
    w.writerows(people)

with open("people.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"], int(row["age"]) * 2)
# -> Ada 72
# -> Bo 50

with open("people.csv", newline="") as f:
    print(next(csv.DictReader(f)))
# -> {'name': 'Ada', 'age': '36'}
```

### `D20-05`: `csv_plus.py` (`Manual §27.1`)
```python
import csv, io

csv.register_dialect("pipes", delimiter="|",
                     quoting=csv.QUOTE_ALL)
buf = io.StringIO()
csv.writer(buf, dialect="pipes").writerow(["Ada", 36])
print(buf.getvalue().strip())   # -> "Ada"|"36"

rows = ["name,age", "Ada,36", "Bo,", "Cy,abc"]
good, bad = [], []
for row in csv.DictReader(rows):
    try:
        row["age"] = int(row["age"])
        good.append(row)
    except ValueError:
        bad.append(row["name"])
print(len(good), bad)           # -> 1 ['Bo', 'Cy']
```
