"""
Module 21: Custom Exceptions, ExceptionGroups & File Errors — Executable Examples
Classroom Reference: Week 4 • Day 18 Slides 2–7 (Manual §22.2–22.7, §23.3)
Target: Python 3.11+ (Required for ExceptionGroup, except*, and add_note(); verified on 3.15.2)

Hardening Guarantees:
- Runs filesystem error tests strictly inside tempfile.TemporaryDirectory()
- Cross-platform hardened for Windows (PermissionError on open(folder)) vs POSIX (IsADirectoryError)
- Cleanly asserts Python 3.11+ ExceptionGroup & partial except* propagation semantics
"""

import errno
import os
import sys
import tempfile
from pathlib import Path


# ==============================================================================
# 1. Defining Custom Exceptions [Course: D18-03 · Manual §22.2–22.3]
# ==============================================================================

class InsufficientFundsError(Exception):
    pass


def withdraw(balance: float, amount: float) -> float:
    if amount > balance:
        raise InsufficientFundsError(f"Need {amount}, have {balance}")
    return balance - amount


def demo_custom_exceptions():
    assert issubclass(InsufficientFundsError, Exception)
    assert withdraw(100, 40) == 60
    try:
        withdraw(50, 80)
        assert False, "Should have raised InsufficientFundsError"
    except InsufficientFundsError as e:
        assert str(e) == "Need 80, have 50"


# ==============================================================================
# 2. Designing an Exception Hierarchy [Course: D18-04 · Manual §22.4]
# ==============================================================================

class BankError(Exception):
    pass


class BankInsufficientFundsError(BankError):
    pass


class InvalidPINError(BankError):
    pass


def demo_exception_hierarchy():
    try:
        raise InvalidPINError("3 failed attempts")
    except BankError as e:
        assert isinstance(e, InvalidPINError)
        assert f"{type(e).__name__} - {e}" == "InvalidPINError - 3 failed attempts"


# ==============================================================================
# 3. Exceptions Carrying Data & super().__init__ Trap [Course: D18-05 · §22.3, 22.5]
# ==============================================================================

class ValidationError(Exception):
    def __init__(self, field: str, value, reason: str):
        self.field, self.value = field, value
        self.reason = reason
        super().__init__(f"{field}={value!r}: {reason}")

    def __repr__(self) -> str:
        return f"ValidationError({self.field!r})"


class BrokenNoSuperError(Exception):
    """Demonstrates pitfall if __init__ skips super().__init__()."""
    def __init__(self, field: str, reason: str = "bad"):
        self.field = field
        self.reason = reason


def demo_data_carrying_exceptions():
    try:
        raise ValidationError("email", "ada@", "missing domain")
    except ValidationError as e:
        assert str(e) == "email='ada@': missing domain"
        assert e.field == "email"
        assert repr(e) == "ValidationError('email')"

    # Without super().__init__(formatted_msg):
    # 1. Positional args stay raw tuple in .args
    b_pos = BrokenNoSuperError("age", "negative")
    assert b_pos.args == ("age", "negative")
    assert str(b_pos) == "('age', 'negative')"
    # 2. Keyword args leave .args completely empty -> str() is ''!
    b_kw = BrokenNoSuperError(field="age", reason="negative")
    assert b_kw.args == ()
    assert str(b_kw) == ""


# ==============================================================================
# 4. ExceptionGroup, except* & add_note() [Course: D18-06 · Manual §22.6–22.7]
# ==============================================================================

def demo_exception_groups_and_notes():
    if sys.version_info < (3, 11):
        return

    # Classroom groups.py
    errors = []
    for value in ["5", "x", "-1"]:
        try:
            n = int(value)
            if n < 0:
                raise ValueError(f"negative: {n}")
        except ValueError as e:
            e.add_note(f"while parsing {value!r}")
            errors.append(e)

    captured = []
    try:
        raise ExceptionGroup("bad input", errors)
    except* ValueError as group:
        for e in group.exceptions:
            captured.append((str(e), e.__notes__[0]))

    assert len(captured) == 2
    assert captured[0][1] == "while parsing 'x'"
    assert captured[1] == ("negative: -1", "while parsing '-1'")

    # Partial handling with except*: TypeError propagates while ValueError is caught
    mixed_group = ExceptionGroup("mixed", [ValueError("bad val"), TypeError("bad type")])
    caught_vals = []
    propagated_types = []
    try:
        try:
            raise mixed_group
        except* ValueError as vg:
            caught_vals.extend(str(e) for e in vg.exceptions)
    except* TypeError as tg:
        propagated_types.extend(str(e) for e in tg.exceptions)

    assert caught_vals == ["bad val"]
    assert propagated_types == ["bad type"]


# ==============================================================================
# 5. Handling File Errors Safely Across OSes [Course: D18-07 · Manual §23.3]
# ==============================================================================

def read_config_portable(path: str) -> str:
    """
    Cross-platform hardened version of safe_open.py:
    - Missing file -> returns ""
    - Folder -> returns "" cleanly on BOTH Windows (PermissionError on open) & POSIX (IsADirectoryError)
    - Real PermissionError on non-directory file -> re-raises
    """
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""
    except IsADirectoryError:
        return ""
    except PermissionError:
        if os.path.isdir(path):
            # Windows raises PermissionError when opening a directory!
            return ""
        raise


def demo_file_error_handling():
    assert issubclass(FileNotFoundError, OSError)
    assert issubclass(IsADirectoryError, OSError)
    assert issubclass(PermissionError, OSError)

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        cfg = root / "app.cfg"
        cfg.write_text("port=8080", encoding="utf-8")

        assert read_config_portable(str(cfg)) == "port=8080"
        assert read_config_portable(str(root / "missing.cfg")) == ""
        assert read_config_portable(str(root)) == ""  # Portable folder handling


# ==============================================================================
# 6. Supplementary Day 18 Agenda: errno, EAFP vs LBYL & Modes [§23.4–§24.7]
# ==============================================================================

def demo_errno_eafp_modes_and_encoding():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        # §23.4 OSError & errno check
        try:
            open(root / "nope.txt", "r", encoding="utf-8")
            assert False
        except OSError as e:
            assert e.errno == errno.ENOENT

        # §24.6 Exclusive mode 'x' raises FileExistsError (errno.EEXIST)
        excl = root / "unique.txt"
        with open(excl, "x", encoding="utf-8") as f:
            f.write("created once")
        try:
            open(excl, "x", encoding="utf-8")
            assert False
        except FileExistsError as e:
            assert e.errno == errno.EEXIST

        # §24.2 Binary mode strictly rejects encoding=
        try:
            open(excl, "rb", encoding="utf-8")  # type: ignore
            assert False
        except ValueError as e:
            assert "binary mode doesn't take an encoding" in str(e)

        # §24.7 UTF-8 explicit encoding preserves Unicode (₦, é) across OSes
        uni = root / "unicode.txt"
        with open(uni, "w", encoding="utf-8") as f:
            f.write("₦5,000 Café")
        assert uni.read_text(encoding="utf-8") == "₦5,000 Café"


def main():
    print("Running Module 21: Custom Exceptions, ExceptionGroups & File Errors Examples...")
    demo_custom_exceptions()
    demo_exception_hierarchy()
    demo_data_carrying_exceptions()
    demo_exception_groups_and_notes()
    demo_file_error_handling()
    demo_errno_eafp_modes_and_encoding()
    print("All Module 21 examples executed successfully!")


if __name__ == "__main__":
    main()
