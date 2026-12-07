"""
Module 20: CSV, JSON, Binary Files & Pickle — Phase 1 Executable Examples (CSV Core)
Classroom Reference: Week 4 • Day 20 Slides 1–5 (Manual §26.1–27.1)
Target: Python 3.10+ (Verified on Python 3.15.2)

Hardening Guarantees:
- Isolated tempfile.TemporaryDirectory() for all file reads/writes
- Strict newline='' and encoding='utf-8' discipline
- Clean dialect registration & teardown in finally block
"""

import csv
import gzip
import io
import json
import pickle
import struct
import tempfile
import zipfile
from datetime import date
from pathlib import Path


# ==============================================================================
# 1. Day 20 Title Preview: CSV -> JSON Pipeline [Course: D20-01]
# ==============================================================================

def demo_day20_csv_to_json_bridge():
    with tempfile.TemporaryDirectory() as tmp:
        csv_path = Path(tmp) / "scores.csv"
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows([["name", "score"], ["Ada", 91], ["Bo", 78]])

        with open(csv_path, "r", newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))

        assert rows == [{"name": "Ada", "score": "91"}, {"name": "Bo", "score": "78"}]
        dumped = json.dumps(rows, indent=2)
        assert '"name": "Ada"' in dumped
        assert '"score": "91"' in dumped


# ==============================================================================
# 2. csv.reader & csv.writer [Course: D20-03 · Manual §26.1–26.2]
# ==============================================================================

def demo_csv_reader_and_writer():
    with tempfile.TemporaryDirectory() as tmp:
        scores_path = Path(tmp) / "scores.csv"
        rows = [
            ["name", "city", "score"],
            ["Ada", "Lagos", 91],
            ["Bo", "Abuja, FCT", 78],
        ]

        with open(scores_path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(rows)

        parsed = []
        with open(scores_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader)
            assert header == ["name", "city", "score"]
            for name, city, score in reader:
                assert isinstance(score, str)
                parsed.append((name, city, int(score) + 1))

        assert parsed == [("Ada", "Lagos", 92), ("Bo", "Abuja, FCT", 79)]

        raw_lines = scores_path.read_text(encoding="utf-8").splitlines()
        assert raw_lines[2] == 'Bo,"Abuja, FCT",78'

        # Custom semicolon delimiter
        semi_buf = io.StringIO()
        csv.writer(semi_buf, delimiter=";").writerow(["k", "v"])
        assert semi_buf.getvalue().strip() == "k;v"


# ==============================================================================
# 3. csv.DictReader & csv.DictWriter Traps [Course: D20-04 · Manual §27.1]
# ==============================================================================

def demo_dict_reader_and_writer():
    with tempfile.TemporaryDirectory() as tmp:
        people_path = Path(tmp) / "people.csv"
        people = [{"name": "Ada", "age": 36}, {"name": "Bo", "age": 25}]

        with open(people_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["name", "age"])
            w.writeheader()
            w.writerows(people)

        with open(people_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            first = next(reader)
            assert first == {"name": "Ada", "age": "36"}  # age is still str!
            second = next(reader)
            assert int(second["age"]) * 2 == 50

        # Trap: Extra key raises ValueError by default ('raise'), ignored with 'ignore'
        extra_record = [{"name": "Cy", "age": 40, "secret": "drop_me"}]
        buf_fail = io.StringIO()
        try:
            w_strict = csv.DictWriter(buf_fail, fieldnames=["name", "age"])
            w_strict.writerows(extra_record)
            assert False, "Expected ValueError for extra key"
        except ValueError as e:
            assert "fields not in fieldnames" in str(e)

        buf_ok = io.StringIO()
        w_ignore = csv.DictWriter(buf_ok, fieldnames=["name", "age"], extrasaction="ignore")
        w_ignore.writeheader()
        w_ignore.writerows(extra_record)
        assert buf_ok.getvalue().splitlines() == ["name,age", "Cy,40"]


# ==============================================================================
# 4. Dialects, Quoting Modes & Row Validation [Course: D20-05 · Manual §27.1]
# ==============================================================================

def demo_advanced_csv_dialects_and_validation():
    dialect_name = "bcpd_mod20_pipes"
    csv.register_dialect(dialect_name, delimiter="|", quoting=csv.QUOTE_ALL)
    try:
        buf = io.StringIO()
        csv.writer(buf, dialect=dialect_name).writerow(["Ada", 36])
        assert buf.getvalue().strip() == '"Ada"|"36"'

        # QUOTE_NONNUMERIC converts unquoted numeric literals on read
        num_buf = io.StringIO()
        csv.writer(num_buf, quoting=csv.QUOTE_NONNUMERIC).writerow(["Ada", 36, 9.5])
        assert num_buf.getvalue().strip() == '"Ada",36,9.5'
        num_buf.seek(0)
        parsed_num = next(csv.reader(num_buf, quoting=csv.QUOTE_NONNUMERIC))
        assert parsed_num == ["Ada", 36.0, 9.5]
    finally:
        csv.unregister_dialect(dialect_name)

    # Row-level error quarantine
    rows = ["name,age", "Ada,36", "Bo,", "Cy,abc"]
    good, bad = [], []
    for row in csv.DictReader(rows):
        try:
            row["age"] = int(row["age"])  # type: ignore
            good.append(row)
        except ValueError:
            bad.append(row["name"])

    assert len(good) == 1
    assert good[0]["age"] == 36
    assert bad == ["Bo", "Cy"]


# ==============================================================================
# 5. Python <-> JSON Types, Core API, Errors & JSONL [Course: D20-06 to D20-09]
# ==============================================================================

def demo_json_basics_errors_and_jsonl():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        # JSON type transformations (D20-06)
        payload = {"name": "Ada", "ok": True, "boss": None, "nums": (1, 2), 99: "int_key"}
        dumped_str = json.dumps(payload)
        reloaded = json.loads(dumped_str)
        assert reloaded["99"] == "int_key"       # int key became string!
        assert reloaded["nums"] == [1, 2]        # tuple became list!
        assert json.dumps(None) == "null"

        # Mixed str + int keys crash ONLY when sort_keys=True compares keys before stringifying
        try:
            json.dumps(payload, sort_keys=True)
            assert False
        except TypeError:
            pass

        # JSON file load/dump & ensure_ascii=False (D20-07)
        json_p = root / "data.json"
        with open(json_p, "w", encoding="utf-8") as f:
            json.dump({"currency": "₦", "user": "Ada"}, f, indent=2, ensure_ascii=False)
        assert "₦" in json_p.read_text(encoding="utf-8")
        with open(json_p, "r", encoding="utf-8") as f:
            assert json.load(f) == {"currency": "₦", "user": "Ada"}

        # JSON errors & NaN surprise (D20-08)
        for bad in ['{"a": 1,}', "{'a': 1}", ""]:
            try:
                json.loads(bad)
                assert False
            except json.JSONDecodeError as e:
                assert issubclass(json.JSONDecodeError, ValueError)
                assert e.colno >= 1

        # Default accepts NaN; parse_constant rejects strict violations
        assert isinstance(json.loads('{"a": NaN}')["a"], float)
        try:
            def reject_const(val):
                raise ValueError(f"Invalid constant: {val}")
            json.loads('{"a": NaN}', parse_constant=reject_const)
            assert False
        except ValueError:
            pass

        # Unserializable set raises TypeError unless default= given
        try:
            json.dumps({"when": {1, 2}})
            assert False
        except TypeError:
            pass

        # Nested JSON & JSONL streaming (D20-09)
        nested = {"user": {"name": "Ada", "skills": ["Python", "SQL"]}}
        curr = nested
        for key in "user.skills.1".split("."):
            curr = curr[int(key)] if isinstance(curr, list) else curr[key]
        assert curr == "SQL"

        jsonl_p = root / "events.jsonl"
        jsonl_p.write_text('{"id": 1, "ok": true}\n{"id": 2, "ok": false}\n', encoding="utf-8")
        with open(jsonl_p, "r", encoding="utf-8") as f:
            ids = [json.loads(ln)["id"] for ln in f if ln.strip()]
        assert ids == [1, 2]


# ==============================================================================
# 6. Binary Struct, Pickle & Compression (gzip / zipfile) [D20-10 to D20-12]
# ==============================================================================

def demo_struct_pickle_and_compression():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        # struct packing (D20-10): '<' removes alignment padding -> 4 + 4 + 5 = 13 bytes
        rec = struct.pack("<i f 5s", 42, 3.14, b"Hello")
        assert len(rec) == 13
        n, x, s = struct.unpack("<i f 5s", rec)
        assert n == 42 and round(x, 2) == 3.14 and s == b"Hello"
        # Erratum: single 's' keeps only 1 byte
        assert struct.unpack("<1s", struct.pack("<1s", b"Hello")) == (b"H",)

        bin_p = root / "data.bin"
        bin_p.write_bytes(rec)
        with open(bin_p, "rb") as f:
            f.seek(4)
            assert f.read(4) == rec[4:8]
            assert f.tell() == 8

        # pickle serialization (D20-11): preserves set & date
        state = {"user": "ada", "seen": {1, 2, 3}, "since": date(2026, 1, 5)}
        pkl_p = root / "state.pkl"
        with open(pkl_p, "wb") as f:
            pickle.dump(state, f)
        with open(pkl_p, "rb") as f:
            restored = pickle.load(f)
        assert restored == state and isinstance(restored["seen"], set)
        blob = pickle.dumps([1, 2])
        assert isinstance(blob, bytes) and pickle.loads(blob) == [1, 2]

        # gzip & zipfile (D20-12)
        gz_p = root / "data.json.gz"
        with gzip.open(gz_p, "wt", encoding="utf-8") as f:
            json.dump({"message": "Hello", "number": 42}, f)
        with gzip.open(gz_p, "rt", encoding="utf-8") as f:
            assert json.load(f) == {"message": "Hello", "number": 42}

        raw_txt = root / "a.txt"
        raw_txt.write_text("A" * 1000, encoding="utf-8")
        zip_p = root / "pack.zip"
        with zipfile.ZipFile(zip_p, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(raw_txt, arcname="a.txt")
        with zipfile.ZipFile(zip_p, "r") as z:
            infos = z.infolist()
            assert len(infos) == 1
            assert infos[0].filename == "a.txt"
            assert infos[0].file_size == 1000
            assert infos[0].compress_size < 100  # Actually deflated!
            out_dir = root / "unzipped"
            z.extractall(out_dir)
            assert (out_dir / "a.txt").read_text(encoding="utf-8") == "A" * 1000


def main():
    print("Running Module 20 (Complete Day 20 Suite) Executable Examples...")
    demo_day20_csv_to_json_bridge()
    demo_csv_reader_and_writer()
    demo_dict_reader_and_writer()
    demo_advanced_csv_dialects_and_validation()
    demo_json_basics_errors_and_jsonl()
    demo_struct_pickle_and_compression()
    print("All Module 20 examples executed successfully!")


if __name__ == "__main__":
    main()
