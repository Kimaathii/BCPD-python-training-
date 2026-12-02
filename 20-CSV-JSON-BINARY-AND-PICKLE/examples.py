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
import io
import json
import tempfile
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


def main():
    print("Running Module 20 (Phase 1: CSV Core) Executable Examples...")
    demo_day20_csv_to_json_bridge()
    demo_csv_reader_and_writer()
    demo_dict_reader_and_writer()
    demo_advanced_csv_dialects_and_validation()
    print("All Module 20 Phase 1 examples executed successfully!")


if __name__ == "__main__":
    main()
