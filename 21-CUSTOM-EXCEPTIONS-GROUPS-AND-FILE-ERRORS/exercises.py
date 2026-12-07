"""
Module 21: Custom Exceptions, ExceptionGroups & File Errors — Progressive Exercises
Classroom Reference: Week 4 • Day 18 Slides 2–7 (Manual §22.2–22.7, §23.3)
Target: Python 3.11+ (Verified on Python 3.15.2)

Exercises:
- Level 1: Domain Exception Hierarchy (BankError -> InsufficientFundsError / InvalidPINError)
- Level 2: Data-Carrying ValidationError with Structured Attributes & __repr__
- Level 3: Batch Form Validator with ExceptionGroup, add_note(), & except* Splitting
- Level 4: Cross-Platform Safe File Reader (FileNotFoundError, Windows/POSIX Directory Guard)
"""

import os
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Tuple


# ==============================================================================
# Level 1: Two-Level Domain Exception Hierarchy
# ==============================================================================
class BankError(Exception):
    """Base error for banking operations."""
    pass


class InsufficientFundsError(BankError):
    pass


class InvalidPINError(BankError):
    pass


def process_atm_withdrawal(balance: float, amount: float, pin: str, expected_pin: str) -> float:
    """
    - Raises InvalidPINError if pin != expected_pin
    - Raises InsufficientFundsError if amount > balance
    - Otherwise returns remaining balance.
    """
    if pin != expected_pin:
        raise InvalidPINError("Invalid PIN entered")
    if amount > balance:
        raise InsufficientFundsError(f"Need {amount}, have {balance}")
    return balance - amount


# ==============================================================================
# Level 2: Data-Carrying Exception Class
# ==============================================================================
class FieldValidationError(Exception):
    """
    Stores self.field, self.value, self.reason and initializes Exception base message
    as f'{field}={value!r}: {reason}'. Custom __repr__ returns f'FieldValidationError({field!r})'.
    """
    def __init__(self, field: str, value: Any, reason: str):
        self.field = field
        self.value = value
        self.reason = reason
        super().__init__(f"{field}={value!r}: {reason}")

    def __repr__(self) -> str:
        return f"FieldValidationError({self.field!r})"


# ==============================================================================
# Level 3: Batch Parser With add_note() & ExceptionGroup
# ==============================================================================
def parse_positive_ints_batch(raw_values: List[str]) -> Tuple[List[int], List[Tuple[str, str]]]:
    """
    Tries parsing each string in raw_values as a strictly non-negative integer (>= 0).
    - Valid integers are collected in valid_ints.
    - ValueErrors get a note via e.add_note(f'input={item!r}') and are bundled into an ExceptionGroup.
    - Uses except* ValueError to extract (str(e), e.__notes__[0]) tuples cleanly.
    Returns (valid_ints, error_summaries).
    """
    valid_ints: List[int] = []
    collected_errors: List[ValueError] = []

    for item in raw_values:
        try:
            num = int(item)
            if num < 0:
                raise ValueError(f"negative: {num}")
            valid_ints.append(num)
        except ValueError as e:
            e.add_note(f"input={item!r}")
            collected_errors.append(e)

    error_summaries: List[Tuple[str, str]] = []
    if collected_errors:
        try:
            raise ExceptionGroup("batch validation failed", collected_errors)
        except* ValueError as group:
            for err in group.exceptions:
                error_summaries.append((str(err), err.__notes__[0]))

    return valid_ints, error_summaries


# ==============================================================================
# Level 4: Cross-Platform Safe File Reader
# ==============================================================================
def safe_read_text_file(path: str) -> Tuple[str, str]:
    """
    Safely attempts to read UTF-8 text from path:
    - On success: returns ('OK', file_contents)
    - If path does not exist (FileNotFoundError): returns ('MISSING', '')
    - If path is a directory (IsADirectoryError OR Windows PermissionError on dir): returns ('IS_DIR', '')
    - On genuine PermissionError on a file: re-raises PermissionError.
    """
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


# ==============================================================================
# Self-Verification Tests
# ==============================================================================
def test_exercises():
    # Test Level 1
    assert process_atm_withdrawal(200, 50, "1234", "1234") == 150
    for bad_call, expected_cls in [
        ((200, 50, "0000", "1234"), InvalidPINError),
        ((20, 50, "1234", "1234"), InsufficientFundsError),
    ]:
        try:
            process_atm_withdrawal(*bad_call)
            assert False
        except BankError as be:
            assert isinstance(be, expected_cls)

    # Test Level 2
    err = FieldValidationError("username", "", "cannot be empty")
    assert err.field == "username"
    assert err.value == ""
    assert err.reason == "cannot be empty"
    assert str(err) == "username='': cannot be empty"
    assert repr(err) == "FieldValidationError('username')"

    # Test Level 3
    good, errs = parse_positive_ints_batch(["10", "abc", "-3", "20"])
    assert good == [10, 20]
    assert len(errs) == 2
    assert errs[0][1] == "input='abc'"
    assert errs[1] == ("negative: -3", "input='-3'")

    # Test Level 4
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        ok_file = root / "config.txt"
        ok_file.write_text("env=prod", encoding="utf-8")

        assert safe_read_text_file(str(ok_file)) == ("OK", "env=prod")
        assert safe_read_text_file(str(root / "absent.txt")) == ("MISSING", "")
        assert safe_read_text_file(str(root)) == ("IS_DIR", "")

        # Test Level 5 (Lab 18.1 Safe File Reader with Custom Domain Hierarchy)
        assert read_text_or_raise_domain_error(str(ok_file)) == "env=prod"

        for bad_target, expected_err in [
            (str(root / "absent.txt"), MissingSourceError),
            (str(root), DirectoryTargetError),
        ]:
            try:
                read_text_or_raise_domain_error(bad_target)
                assert False
            except FileReaderError as fe:
                assert isinstance(fe, expected_err)
                assert fe.__cause__ is not None

        bad_utf8 = root / "bad.bin"
        bad_utf8.write_bytes(b"\xff\xfe\xfd")
        try:
            read_text_or_raise_domain_error(str(bad_utf8))
            assert False
        except CorruptEncodingError as ce:
            assert isinstance(ce.__cause__, UnicodeDecodeError)


# ==============================================================================
# Level 5: Lab 18.1 — Safe File Reader With Custom Exceptions
# ==============================================================================
class FileReaderError(Exception):
    """Base error for Lab 18.1 domain file reader."""
    pass


class MissingSourceError(FileReaderError):
    pass


class DirectoryTargetError(FileReaderError):
    pass


class CorruptEncodingError(FileReaderError):
    pass


def read_text_or_raise_domain_error(path: str) -> str:
    """
    Lab 18.1: EAFP file reader mapping OS/encoding failures into domain hierarchy
    using explicit exception chaining ('from e').
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError as e:
        raise MissingSourceError(f"Missing file: {path}") from e
    except IsADirectoryError as e:
        raise DirectoryTargetError(f"Target is directory: {path}") from e
    except PermissionError as e:
        if os.path.isdir(path):
            raise DirectoryTargetError(f"Target is directory: {path}") from e
        raise FileReaderError(f"Permission denied: {path}") from e
    except UnicodeDecodeError as e:
        raise CorruptEncodingError(f"Invalid UTF-8 bytes in: {path}") from e


if __name__ == "__main__":
    test_exercises()
    print("All Module 21 exercises PASSED cleanly.")
