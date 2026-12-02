"""
Module 20: CSV, JSON, Binary Files & Pickle — Phase 1 Exercises (CSV Core)
Classroom Reference: Week 4 • Day 20 Slides 1–5 (Manual §26.1–27.1)
Target: Python 3.10+ (Verified on Python 3.15.2)

Exercises:
- Level 1: Safe CSV Reader with Embedded Commas & Type Casting
- Level 2: DictWriter Schema Filter (extrasaction='ignore' + writeheader)
- Level 3: Custom Dialect Formatter (in-memory StringIO, QUOTE_ALL)
- Level 4: Streaming CSV Validator & Quarantine Summary
"""

import csv
import io
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Tuple


# ==============================================================================
# Level 1: Safe CSV Reader & Score Aggregator
# ==============================================================================
def load_scores_total(csv_path: str) -> Dict[str, int]:
    """
    Reads csv_path with columns ['name', 'city', 'score'] using newline='' and encoding='utf-8'.
    Casts score strings to int and returns dict mapping name -> int(score).
    """
    result: Dict[str, int] = {}
    with open(csv_path, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        _ = next(reader, None)  # skip header row
        for row in reader:
            if not row:
                continue
            name, _, score = row
            result[name] = int(score)
    return result


# ==============================================================================
# Level 2: Strict Schema DictWriter
# ==============================================================================
def write_schema_csv(csv_path: str, fieldnames: List[str], records: List[Dict[str, Any]]) -> None:
    """
    Writes records to csv_path containing ONLY keys specified in fieldnames
    by configuring extrasaction='ignore', writing the header row first.
    """
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(records)


# ==============================================================================
# Level 3: Custom Dialect Serializer
# ==============================================================================
def format_with_pipe_dialect(rows: List[List[Any]]) -> str:
    """
    Formats rows into a string using delimiter='|' and quoting=csv.QUOTE_ALL
    inside io.StringIO without mutating global dialect state permanently.
    """
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter="|", quoting=csv.QUOTE_ALL, lineterminator="\n")
    writer.writerows(rows)
    return buf.getvalue().strip()


# ==============================================================================
# Level 4: Streaming Row Validator & Quarantine
# ==============================================================================
def validate_csv_stream(lines: List[str]) -> Tuple[List[Dict[str, Any]], List[str]]:
    """
    Parses lines via csv.DictReader (columns: name, age, score).
    Converts age to int and score to float.
    - Valid rows go into valid_rows list.
    - Rows triggering ValueError (missing/non-numeric fields) record row['name'] in bad_names.
    Returns (valid_rows, bad_names).
    """
    valid_rows: List[Dict[str, Any]] = []
    bad_names: List[str] = []
    for row in csv.DictReader(lines):
        try:
            age_val = int(row["age"])
            score_val = float(row["score"])
            valid_rows.append({
                "name": row["name"],
                "age": age_val,
                "score": score_val,
            })
        except (ValueError, TypeError):
            bad_names.append(row.get("name", "<unknown>"))
    return valid_rows, bad_names


# ==============================================================================
# Self-Verification Tests
# ==============================================================================
def test_exercises():
    with tempfile.TemporaryDirectory() as tmp:
        # Test Level 1
        scores_p = Path(tmp) / "scores.csv"
        with open(scores_p, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows([
                ["name", "city", "score"],
                ["Ada", "Lagos", 91],
                ["Bo", "Abuja, FCT", 78],
            ])
        assert load_scores_total(str(scores_p)) == {"Ada": 91, "Bo": 78}

        # Test Level 2
        out_p = Path(tmp) / "filtered.csv"
        records = [
            {"name": "Ada", "age": 36, "internal_id": 999},
            {"name": "Bo", "age": 25, "secret": "xyz"},
        ]
        write_schema_csv(str(out_p), ["name", "age"], records)
        with open(out_p, "r", newline="", encoding="utf-8") as f:
            loaded = list(csv.DictReader(f))
        assert loaded == [{"name": "Ada", "age": "36"}, {"name": "Bo", "age": "25"}]

    # Test Level 3
    pipe_str = format_with_pipe_dialect([["Ada", 36], ["Bo", 25]])
    assert pipe_str == '"Ada"|"36"\n"Bo"|"25"'

    # Test Level 4
    stream = [
        "name,age,score",
        "Ada,36,91.5",
        "Bo,,80",
        "Cy,abc,70",
        "Di,22,bad_float",
    ]
    good, bad = validate_csv_stream(stream)
    assert good == [{"name": "Ada", "age": 36, "score": 91.5}]
    assert bad == ["Bo", "Cy", "Di"]


if __name__ == "__main__":
    test_exercises()
    print("All Module 20 Phase 1 (CSV Core) exercises PASSED cleanly.")
