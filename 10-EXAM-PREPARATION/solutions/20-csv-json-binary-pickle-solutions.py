"""
Module 20 Reference Solutions: CSV, JSON, Binary Files & Pickle (Phase 1: CSV Core)
Classroom Reference: Week 4 • Day 20 Slides 1–5 (Manual §26.1–27.1)
Target: Python 3.10+ (Verified on Python 3.15.2)
"""

import csv
import io
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Tuple


def load_scores_total_solution(csv_path: str) -> Dict[str, int]:
    result: Dict[str, int] = {}
    with open(csv_path, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        _ = next(reader, None)
        for row in reader:
            if row:
                result[row[0]] = int(row[2])
    return result


def write_schema_csv_solution(csv_path: str, fieldnames: List[str], records: List[Dict[str, Any]]) -> None:
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(records)


def format_with_pipe_dialect_solution(rows: List[List[Any]]) -> str:
    buf = io.StringIO()
    csv.writer(buf, delimiter="|", quoting=csv.QUOTE_ALL, lineterminator="\n").writerows(rows)
    return buf.getvalue().strip()


def validate_csv_stream_solution(lines: List[str]) -> Tuple[List[Dict[str, Any]], List[str]]:
    valid_rows: List[Dict[str, Any]] = []
    bad_names: List[str] = []
    for row in csv.DictReader(lines):
        try:
            valid_rows.append({
                "name": row["name"],
                "age": int(row["age"]),
                "score": float(row["score"]),
            })
        except (ValueError, TypeError):
            bad_names.append(row.get("name", "<unknown>"))
    return valid_rows, bad_names


def main():
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "test.csv"
        write_schema_csv_solution(
            str(p),
            ["name", "city", "score"],
            [{"name": "Ada", "city": "Lagos", "score": 91, "extra": True}],
        )
        assert load_scores_total_solution(str(p)) == {"Ada": 91}

    assert format_with_pipe_dialect_solution([["A", 1]]) == '"A"|"1"'
    good, bad = validate_csv_stream_solution(["name,age,score", "Ada,30,95", "Bo,x,10"])
    assert len(good) == 1 and bad == ["Bo"]
    print("Module 20 solutions self-test PASSED.")


if __name__ == "__main__":
    main()
