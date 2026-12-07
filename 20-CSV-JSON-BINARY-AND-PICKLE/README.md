# Module 20: CSV, JSON, Binary Files & Pickle

> **BCPD Certified Python Developer Course — Cohort 2**  
> **Classroom Source:** Week 4 • Day 20 • Wednesday 2 Dec 2026 (`D20-01`–`D20-16` — **100% Captured**)  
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
| `§26.3`, `§27.2` | JSON types, `load`/`loads`/`dump`/`dumps`, errors & streaming | ✅ **Complete (`D20-06`–`D20-09`)** |
| `§26.4` | Binary files & the `struct` module | ✅ **Complete (`D20-10`)** |
| `§26.5` | `pickle`: Python object serialization & security risk | ✅ **Complete (`D20-11`)** |
| `§26.6`, `§28.2` | Compression (`gzip` & `zipfile`) & format comparison | ✅ **Complete (`D20-12`, `D20-13`)** |
| `Lab 20.1` & Quiz | `CSV <-> JSON` converter + Knowledge Check (`5` MCQs) | ✅ **Complete (`D20-14`–`D20-16`)** |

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

## 5. Python $\leftrightarrow$ JSON Types & Core API `[Course: D20-06, D20-07 · Manual §26.3]`

### Python to JSON Conversion Matrix
| Python Type | JSON Equivalent | Certification Exam Trap / Note |
|:---|:---|:---|
| `dict` | `object {}` | **Integer/bool keys turn into strings:** `{1: "a"}` $\rightarrow$ `{"1": "a"}`! |
| `list`, `tuple` | `array []` | **Tuples do NOT round-trip:** `(1, 2)` loads back as **`list` `[1, 2]`**! |
| `str` | `string` | JSON strictly requires **double quotes `"`**, never single quotes `'`. |
| `int`, `float` | `number` | `nan` and `inf` are **not valid strict JSON** (`allow_nan=False` rejects them). |
| `True` / `False` | `true` / `false` | Lowercase in JSON! |
| `None` | `null` | `json.dumps(None)` returns string `'null'`. |
| `set`, `datetime`, classes | *(Unsupported)* | Raises **`TypeError`** unless a custom `default=` function is supplied. |

### `dumps`, `loads`, `dump` & `load`
- **String functions (`s` = string):** `json.dumps(obj)` serializes to JSON `str`; `json.loads(text)` parses a JSON `str` to Python objects.
- **File functions:** `json.dump(obj, f)` writes to an open file stream; `json.load(f)` reads from an open file stream.
- **Useful Options:**
  - `indent=2`: Pretty-prints readable multiline JSON.
  - `sort_keys=True`: Sorts dictionary keys deterministically.
  - `ensure_ascii=False`: Preserves non-ASCII characters (like `é` and `₦`) instead of escaping them as `\u20a6`.

```python
# ORIGINAL CLASSROOM CODE (json_basics.py — D20-07)
import json

data = {"name": "Ada", "ok": True, "boss": None}
text = json.dumps(data)
print(text)                       # -> {"name": "Ada", "ok": true, "boss": null}
print(json.loads(text)["ok"])     # -> True

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
with open("data.json", encoding="utf-8") as f:
    print(json.load(f) == data)   # -> True

out = json.dumps({"b": 1, "a": "₦"}, sort_keys=True, ensure_ascii=False)
print(out)                        # -> {"a": "₦", "b": 1}
```

---

## 6. Handling JSON Errors & Strict Parsing `[Course: D20-08 · Manual §27.2]`

- **`json.JSONDecodeError`:** A subclass of `ValueError` exposing `.msg`, `.lineno`, and `.colno`.
- **Common Causes of Invalid JSON:** Single quotes (`{'a': 1}`), trailing commas (`{"a": 1,}`), empty strings `""`, and comments (`// ...`).
- **The `NaN` Surprise Trap:** Python's `json.loads('{"a": NaN}')` accepts `NaN`, `Infinity`, and `-Infinity` **by default**! Pass **`parse_constant=`** (raising `ValueError`) if strict RFC 8259 JSON compliance is needed.
- **`TypeError` on `dump`/`dumps`:** Passing `set`, `date`, or custom objects raises `TypeError: Object of type set is not JSON serializable`; handle with `default=`.

```python
# ORIGINAL CLASSROOM CODE (json_errors.py — D20-08)
import json

bad_inputs = ['{"a": 1,}', "{'a': 1}", '{"a": NaN}', ""]
for text in bad_inputs:
    try:
        json.loads(text)
        print("parsed:", text)
    except json.JSONDecodeError as e:
        print(e.colno, e.msg)
# -> 8 Illegal trailing comma before end of object
# -> 2 Expecting property name enclosed in double quotes
# -> parsed: {"a": NaN}
# -> 1 Expecting value

try:
    json.dumps({"when": {1, 2}})
except TypeError as e:
    print(e)  # -> Object of type set is not JSON serializable
```

---

## 7. Nested JSON, Schema Validation & Streaming `[Course: D20-09 · Manual §27.2]`

- **Nested Data:** Navigate mixed dicts and lists step-by-step using dict keys and integer list indices (`data["user"]["skills"][1]`).
- **Schema Validation:** Third-party `jsonschema` (`pip install jsonschema` -> `validate(data, schema)`) enforces data contracts beyond syntax.
- **JSON Lines (`.jsonl`) Streaming:** Stores **one complete JSON object per line**, enabling line-by-line $O(1)$-memory streaming of huge logs without loading the entire file into memory.

```python
# ORIGINAL CLASSROOM CODE (json_plus.py — D20-09)
import json

data = {"user": {"name": "Ada", "skills": ["Python", "SQL"]}}

def get_path(d, path):
    for key in path.split("."):
        d = d[int(key)] if isinstance(d, list) else d[key]
    return d

print(get_path(data, "user.skills.1"))  # -> SQL

lines = ['{"id": 1, "ok": true}', '{"id": 2, "ok": false}']
with open("events.jsonl", "w") as f:
    f.write("\n".join(lines))
with open("events.jsonl") as f:
    ids = [json.loads(ln)["id"] for ln in f if ln.strip()]
print(ids)                              # -> [1, 2]
```

---

## 8. Binary Files & The `struct` Module `[Course: D20-10 · Manual §26.4]`

Binary files operate strictly on **`bytes`** objects using `"rb"` / `"wb"` modes — never `str`.
- `struct.pack(fmt, v1, v2, ...)` packs fixed-size binary C records.
- `struct.unpack(fmt, buffer)` unpacks binary bytes back into a Python tuple.
- **Format Codes:** `i` = 4-byte int, `f` = 4-byte float, `d` = 8-byte double, `5s` = 5-byte fixed bytes, `<` = little-endian with **no alignment padding** (`4 + 4 + 5 = 13` bytes).

> [!WARNING]
> **Manual Erratum (Example 26.12):** Using bare `'s'` packs strictly **1 byte** (turning `b"Hello"` into `b"H"`). Always prefix byte length explicitly: **`5s`**.

```python
# ORIGINAL CLASSROOM CODE (binary.py — D20-10)
import struct

rec = struct.pack("<i f 5s", 42, 3.14, b"Hello")
print(len(rec))                               # -> 13
n, x, s = struct.unpack("<i f 5s", rec)
print(n, round(x, 2), s)                      # -> 42 3.14 b'Hello'

with open("data.bin", "wb") as f:
    f.write(rec)
with open("data.bin", "rb") as f:
    f.seek(4)                                 # skip the 4-byte int
    print(f.read(4) == rec[4:8])              # -> True
    print(f.tell())                           # -> 8
```

---

## 9. `pickle`: Python Object Serialization `[Course: D20-11 · Manual §26.5]`

- `pickle.dump(obj, f)` / `pickle.load(f)` operate on **binary** files (`"wb"`, `"rb"`).
- `pickle.dumps(obj)` / `pickle.loads(blob)` work directly with `bytes`.
- **Advantage:** Preserves Python-native types unsupported by JSON (`set`, `tuple`, `datetime.date`, custom class instances).
- **Trade-off:** Python-only and **not** human-readable — use JSON for cross-language APIs and config files.

> [!CAUTION]
> **Critical Security Rule:** **Never unpickle data from an untrusted source.** Loading a crafted `.pkl` payload invokes `__reduce__` hooks that can **execute arbitrary malicious OS commands**!

```python
# ORIGINAL CLASSROOM CODE (pickle_demo.py — D20-11)
import pickle
from datetime import date

state = {"user": "ada", "seen": {1, 2, 3}, "since": date(2026, 1, 5)}
with open("state.pkl", "wb") as f:
    pickle.dump(state, f)

with open("state.pkl", "rb") as f:
    restored = pickle.load(f)
print(restored == state)                      # -> True
print(type(restored["seen"]).__name__)        # -> set
blob = pickle.dumps([1, 2])
print(type(blob).__name__, pickle.loads(blob)) # -> bytes [1, 2]
```

---

## 10. File Compression (`gzip` & `zipfile`) `[Course: D20-12 · Manual §26.6]`

- **`gzip.open(path, mode, encoding=...)`:** Use `"wt"` / `"rt"` + `encoding="utf-8"` for compressed text, or `"wb"` / `"rb"` for raw bytes.
- **`zipfile.ZipFile(path, mode, compression=...)`:**
  - **Trap:** Default compression is `ZIP_STORED` (uncompressed archive!). Always pass **`zipfile.ZIP_DEFLATED`** to actually compress files!
  - `.infolist()` inspects `ZipInfo` metadata entries (`filename`, `file_size`); `.extractall(folder)` / `.extract(name, folder)` unpacks contents.

```python
# ORIGINAL CLASSROOM CODE (compress.py — D20-12)
import gzip, json, zipfile

data = {"message": "Hello", "number": 42}
with gzip.open("data.json.gz", "wt", encoding="utf-8") as f:
    json.dump(data, f)
with gzip.open("data.json.gz", "rt", encoding="utf-8") as f:
    print(json.load(f))                       # -> {'message': 'Hello', 'number': 42}

with open("a.txt", "w") as f:
    f.write("A" * 1000)
with zipfile.ZipFile("pack.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.write("a.txt")
with zipfile.ZipFile("pack.zip") as z:
    for info in z.infolist():
        print(info.filename, info.file_size)  # -> a.txt 1000
    z.extractall("unzipped")
```

---

## 11. Serialization Formats Compared `[Course: D20-13 · Manual §28.2]`

| Format | Pros | Cons | Primary Use Case |
|:---|:---|:---|:---|
| **CSV** | Opens in Excel; simple | Flat tables only; strings only | Data exports, spreadsheets |
| **JSON** | Human-readable; cross-language | Limited types; verbose | Web APIs, structured config files |
| **Pickle** | Supports nearly any Python object | Unsafe for untrusted input; Python-only | Internal Python caches / checkpoints |
| **YAML** | Human-readable; supports comments | Third-party dependency; slower | Application & DevOps config files |
| **MessagePack** | Compact binary; cross-language | Not human-readable | High-speed binary messaging |
| **Protobuf** | Fast binary; strict schema | Requires `.proto` compile step | Microservices, telemetry streams |

---

## 12. Lab 20.1 & Day 20 Knowledge Check `[Course: D20-14, D20-15, D20-16]`

### Lab 20.1 — `CSV <-> JSON` Converter (`convert.py`, `Manual §26.7`)
1. Read `scores.csv` via `csv.DictReader`, cast numeric fields (`int`), write `scores.json` (`indent=2`).
2. Implement reverse conversion reading `scores.json` and writing a verified CSV via `csv.DictWriter`.
3. Handle missing files (`FileNotFoundError`), malformed JSON (`JSONDecodeError`), and missing columns (`KeyError`).
4. Persist a settings dictionary with `pickle` (`"wb"`/`"rb"`), reload it, and contrast why JSON is preferred over Pickle for external interchange.

### Classroom Knowledge Check Solutions (`D20-15 / D20-16`)
| # | Question | Correct Answer | Explanation |
|:---:|:---|:---:|:---|
| **1** | Why open CSV files with `newline=""`? | **B · The `csv` module handles line endings** | Prevents Windows `\n` translation from writing `\r\r\n` (blank rows between data lines). |
| **2** | What does `json.dumps(None)` return? | **C · `'null'`** | Python `None` serializes directly to JSON literal `null` (returned as a Python `str`). |
| **3** | A tuple `(1, 2)` saved as JSON and loaded back becomes... | **B · a list** | JSON only has array syntax `[...]`, which deserializes as Python `list` `[1, 2]`. |
| **4** | Which statement about `pickle` is true? | **D · Loading untrusted data can run code** | Unpickling executes object reconstruction hooks that can execute arbitrary code. |
| **5** | What is a JSON Lines (`.jsonl`) file? | **A · One JSON object per line** | Enables streaming line-by-line via `for line in f:` without loading huge files into RAM. |
