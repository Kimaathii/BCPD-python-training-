# Module 20: CSV, JSON, Binary Files & Pickle — Phase 1 (CSV Core)

> **BCPD Certified Python Developer Course — Cohort 2**  
> **Classroom Source:** Week 4 • Day 20 • Wednesday 2 Dec 2026 (`D20-01`–`D20-05`)  
> **Certification Domain:** Domain 6 · File Handling (`10%`)  
> **Student Manual Reference:** Days 26, 27 & 28 (`§26.1–§28.3`)  
> **Prerequisites:** Modules `18` (`try/except`), `19` (`open()`, `seek()`, streaming)

---

## 1. Day 20 Objectives & Agenda `[Course: D20-01, D20-02]`

**Course Scope:** Read and write CSV and JSON safely, handle bad data, pack binary records with `struct`, serialize objects with `pickle`, and compress files (`gzip`/`zipfile`).

```python
# ORIGINAL CLASSROOM CODE (day20.py — D20-01)
import csv, json
with open("scores.csv", newline="") as f:
    rows = list(csv.DictReader(f))
print(json.dumps(rows, indent=2))
```

### Day 20 Roadmap & Capture Status
| Manual Ref | Topic | Module 20 Status |
|:---:|:---|:---:|
| `§26.1–26.2` | CSV: `csv.reader` & `csv.writer` | ✅ **Captured (`D20-03`)** |
| `§27.1` | `csv.DictReader` & `csv.DictWriter` | ✅ **Captured (`D20-04`)** |
| `§27.1` | Advanced CSV: big files, dialects & validation | ✅ **Captured (`D20-05`)** |
| `§26.3`, `§27.2` | JSON types, `load`/`loads`/`dump`/`dumps`, errors & streaming | ⏳ *Pending Day 20 Slides `6+`* |
| `§26.4` | Binary files & the `struct` module | ⏳ *Pending Day 20 Slides `6+`* |
| `§26.5` | `pickle`: Python object serialization & security risk | ⏳ *Pending Day 20 Slides `6+`* |
| `§26.6`, `§28.2` | Compression (`gzip` & `zipfile`) & format comparison | ⏳ *Pending Day 20 Slides `6+`* |
| `Lab 20.1` | `CSV <-> JSON` converter | ⏳ *Pending Day 20 Slides `6+`* |

---

## 2. CSV: `csv.reader` & `csv.writer` `[Course: D20-03 · Manual §26.1–26.2]`

Splitting CSV files manually with `line.split(",")` breaks immediately when text values contain embedded commas (like `"Abuja, FCT"`), quotes, or newlines. Always use Python's standard `csv` module.

### Core Rules
1. **Always pass `newline=""` to `open()`:** So the `csv` module controls RFC-4180 line endings directly.
2. **Every parsed cell is a `str`:** `csv.reader(f)` yields `list[str]` for each row. Numeric fields (`"91"`) are **strings** — cast explicitly with `int()` or `float()`.
3. **Automatic Quoting:** Fields containing commas (`"Abuja, FCT"`) are quoted automatically by `csv.writer`.
4. **Custom Separators:** Pass `delimiter=";"` (semicolon) or `delimiter="\t"` (TSV) to handle non-comma files.

```python
# ORIGINAL CLASSROOM CODE (csv_basics.py)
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

> [!CAUTION]
> **Windows `newline=""` Double-Spacing Trap:** On Windows, text mode converts `\n` into `\r\n` by default. Because `csv.writer` already writes `\r\n`, omitting `newline=""` produces `\r\r\n`, inserting a **blank line between every CSV row** when reopened!

---

## 3. `csv.DictReader` & `csv.DictWriter` `[Course: D20-04 · Manual §27.1]`

Using dictionaries prevents brittle positional indexing (`row[2]`) when column positions change.

- **`csv.DictReader(f)`:** Uses the first row as header keys automatically and yields each data row as a `dict[str, str]`. (Every value is **still a string**!)
- **`csv.DictWriter(f, fieldnames=[...])`:**
  - Requires `fieldnames` sequence in column order.
  - Must call **`w.writeheader()`** explicitly before `writerow()` / `writerows()`, otherwise no header row is written!
  - **Extra Keys Trap:** If a dictionary has a key not listed in `fieldnames`, `DictWriter` raises **`ValueError: dict contains fields not in fieldnames`** by default unless you pass **`extrasaction="ignore"`**.

```python
# ORIGINAL CLASSROOM CODE (csv_dicts.py)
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

---

## 4. Advanced CSV: Big Files, Dialects & Validation `[Course: D20-05 · Manual §27.1]`

### Streaming & Memory Safety
- For large CSV files, **iterate row-by-row** (`for row in reader:`) or batch into chunks (e.g. `1,000` rows) — **never** call `f.readlines()` or `list(reader)` on gigabyte-scale datasets.

### Dialects & Quoting Modes
Register reusable formatting profiles with `csv.register_dialect(name, ...)`:
- `csv.QUOTE_MINIMAL` *(default)*: Quotes fields only when they contain special chars (delimiter, quotechar, newline).
- `csv.QUOTE_ALL`: Wraps **every** field in quotes (`"Ada"|"36"`).
- `csv.QUOTE_NONNUMERIC`: Quotes all non-numeric strings; unquoted numbers are **automatically converted to `float`** when reading!
- `csv.QUOTE_NONE`: Never quotes fields (requires `escapechar=` if delimiters appear in text, else raises `csv.Error`).

### Row-Level Validation (`io.StringIO` + `try/except`)
```python
# ORIGINAL CLASSROOM CODE (csv_plus.py)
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

---

## 5. Pending Content Boundary (`D20-06+`)

The following sections from the Day 20 Slide 2 Agenda (`§26.3–§28.3`) are reserved cleanly and will be compiled once the remaining Day 20 classroom slides are uploaded:
- `§26.3 / §27.2`: JSON serialization (`json.load`, `loads`, `dump`, `dumps`), Python <-> JSON type mapping, `JSONDecodeError`, nested streaming.
- `§26.4`: Binary files & `struct` (`pack` / `unpack` fixed-width records).
- `§26.5`: `pickle` object serialization & arbitrary code execution security warnings.
- `§26.6 / §28.2`: `gzip`, `zipfile`, serialization comparison matrix, and **Lab 20.1 (`CSV <-> JSON converter`)**.
