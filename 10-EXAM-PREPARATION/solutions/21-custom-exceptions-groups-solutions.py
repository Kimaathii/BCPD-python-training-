"""
Module 21 Reference Solutions: Custom Exceptions, ExceptionGroups & File Errors
Classroom Reference: Week 4 • Day 18 Slides 2–7 (Manual §22.2–22.7, §23.3)
Target: Python 3.11+ (Verified on Python 3.15.2)
"""

import os
import tempfile
from pathlib import Path
from typing import Any, List, Tuple


class BankErrorSolution(Exception):
    pass


class InsufficientFundsErrorSolution(BankErrorSolution):
    pass


class InvalidPINErrorSolution(BankErrorSolution):
    pass


def process_atm_withdrawal_solution(balance: float, amount: float, pin: str, expected_pin: str) -> float:
    if pin != expected_pin:
        raise InvalidPINErrorSolution("Invalid PIN entered")
    if amount > balance:
        raise InsufficientFundsErrorSolution(f"Need {amount}, have {balance}")
    return balance - amount


class FieldValidationErrorSolution(Exception):
    def __init__(self, field: str, value: Any, reason: str):
        self.field = field
        self.value = value
        self.reason = reason
        super().__init__(f"{field}={value!r}: {reason}")

    def __repr__(self) -> str:
        return f"FieldValidationErrorSolution({self.field!r})"


def parse_positive_ints_batch_solution(raw_values: List[str]) -> Tuple[List[int], List[Tuple[str, str]]]:
    valid_ints: List[int] = []
    collected: List[ValueError] = []

    for item in raw_values:
        try:
            num = int(item)
            if num < 0:
                raise ValueError(f"negative: {num}")
            valid_ints.append(num)
        except ValueError as e:
            e.add_note(f"input={item!r}")
            collected.append(e)

    summaries: List[Tuple[str, str]] = []
    if collected:
        try:
            raise ExceptionGroup("batch validation failed", collected)
        except* ValueError as group:
            for err in group.exceptions:
                summaries.append((str(err), err.__notes__[0]))

    return valid_ints, summaries


def safe_read_text_file_solution(path: str) -> Tuple[str, str]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return "OK", f.read()
    except FileNotFoundError:
        return "MISSING", ""
    except IsADirectoryError:
        return "IS_DIR", ""
    except PermissionError:
        if os.path.isdir(path):
            return "IS_DIR", ""
        raise


class FileReaderErrorSolution(Exception):
    pass


class MissingSourceErrorSolution(FileReaderErrorSolution):
    pass


class DirectoryTargetErrorSolution(FileReaderErrorSolution):
    pass


class CorruptEncodingErrorSolution(FileReaderErrorSolution):
    pass


def read_text_or_raise_domain_error_solution(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError as e:
        raise MissingSourceErrorSolution(f"Missing file: {path}") from e
    except IsADirectoryError as e:
        raise DirectoryTargetErrorSolution(f"Directory target: {path}") from e
    except PermissionError as e:
        if os.path.isdir(path):
            raise DirectoryTargetErrorSolution(f"Directory target: {path}") from e
        raise FileReaderErrorSolution(f"Permission denied: {path}") from e
    except UnicodeDecodeError as e:
        raise CorruptEncodingErrorSolution(f"Corrupt UTF-8: {path}") from e


def main():
    assert process_atm_withdrawal_solution(100, 25, "11", "11") == 75
    e = FieldValidationErrorSolution("email", "bad", "missing @")
    assert e.field == "email" and "bad" in str(e)

    good, errs = parse_positive_ints_batch_solution(["7", "-2", "nope"])
    assert good == [7] and len(errs) == 2

    with tempfile.TemporaryDirectory() as tmp:
        assert safe_read_text_file_solution(tmp) == ("IS_DIR", "")
        assert safe_read_text_file_solution(str(Path(tmp) / "missing")) == ("MISSING", "")
        ok_p = Path(tmp) / "ok.txt"
        ok_p.write_text("hello", encoding="utf-8")
        assert read_text_or_raise_domain_error_solution(str(ok_p)) == "hello"

    print("Module 21 solutions self-test PASSED.")


if __name__ == "__main__":
    main()
