# Day 18 Classroom Screenshot Inventory & Verbatim Extractions

> **Course:** BCPD — Certified Python Developer Course (Cohort 2)  
> **Capture Batch Date:** Sunday 6 Dec 2026 (`7` files uploaded -> `6` unique slides + `1` visual near-duplicate)  
> **Session Covered:** **Week 4 • Day 18** — *Custom Exceptions, File Errors & File Basics* (`D18-02`–`D18-07`)  
> **Exam Domains:** Domain 5 · Debugging & Error Handling (`15%`) & Domain 6 · File Handling (`10%`)  
> **Student Manual Mapping:** `§22.2–§22.7` & `§23.3–§24.7`, `Lab 18.1`  
> **Curriculum Mapping:** Module 21 (`21-CUSTOM-EXCEPTIONS-GROUPS-AND-FILE-ERRORS`)

---

## 1. Master Slide Index & Provenance Cross-Reference

| Slide Tag | Source File | MD5 Hash (Prefix) | Slide # | Title & Manual Ref | Core Code / Feature Extracted |
|:---|:---|:---:|:---:|:---|:---|
| *(Missing)* | *Not captured* | — | `1` | Day 18 Title Slide | Session cover |
| `[Course: D18-02]` | `WhatsApp Image 2026-12-02 at 21.06.54j.jpeg` | `08B4C3EA` | `2` | Today's objectives & agenda (`§22.2–24.7`, `Lab 18.1`) | 5 objectives & 12-item roadmap |
| `[Course: D18-03]` | `WhatsApp Image 2026-12-02 at 21.06.54z.jpeg` | `1F2CF84A` | `3` | Defining custom exceptions (`§22.2–22.3`) | `custom.py`: `InsufficientFundsError(Exception)`, `Error` suffix |
| `[Course: D18-04]` | `WhatsApp Image 2026-12-02 at 21.06.54yu.jpeg` | `8CC9EDEF` | `4` | Designing an exception hierarchy (`§22.4`) | `hierarchy.py`: `BankError` -> `InsufficientFundsError`, `InvalidPINError` |
| `[Course: D18-05]` | `WhatsApp Image 2026-12-02 at 21.06.54.jpeg` | `2F5D6500` | `5` | Exceptions that carry data (`§22.3, 22.5`) | `validation.py`: `ValidationError`, `super().__init__(...)`, `__repr__` |
| `[Course: D18-06]` | `WhatsApp Image 2026-12-02 at 21.06.53y.jpeg` *(Near-dup: `...53v.jpeg`)* | `24FCEB04` / `9C8921CC` | `6` | `ExceptionGroup` & `add_note()` (3.11+) (`§22.6–22.7`) | `groups.py`: `add_note()`, `ExceptionGroup`, `except* ValueError as group` |
| `[Course: D18-07]` | `WhatsApp Image 2026-12-02 at 21.06.53.jpeg` | `22423128` | `7` | Handling file errors (`§23.3`) | `safe_open.py`: `FileNotFoundError`, `IsADirectoryError`, `PermissionError` (Windows note) |
| *(Pending)* | *Awaiting upload* | — | `8+` | `OSError` & `errno` (`§23.4`), `EAFP vs LBYL` (`§23.5`), `Text vs Binary` (`§24.2`), `Paths` (`§24.3`), `open()` modes (`§24.6`), `Encoding & with` (`§24.7`), `Lab 18.1` | Listed on `D18-02` agenda; reserved cleanly for next capture batch |

---

## 2. Verbatim Code Transcriptions

### `D18-03`: `custom.py` (`Manual §22.2–22.3`)
```python
class InsufficientFundsError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(
            f"Need {amount}, have {balance}")
    return balance - amount

try:
    withdraw(50, 80)
except InsufficientFundsError as e:
    print("Declined:", e)
# -> Declined: Need 80, have 50
```

### `D18-04`: `hierarchy.py` (`Manual §22.4`)
```python
class BankError(Exception): ...
class InsufficientFundsError(BankError): ...
class InvalidPINError(BankError): ...
try:
    raise InvalidPINError("3 failed attempts")
except BankError as e:
    print(type(e).__name__, "-", e)
# -> InvalidPINError - 3 failed attempts
```

### `D18-05`: `validation.py` (`Manual §22.3, 22.5`)
```python
class ValidationError(Exception):
    def __init__(self, field, value, reason):
        self.field, self.value = field, value
        self.reason = reason
        super().__init__(f"{field}={value!r}: {reason}")

    def __repr__(self):
        return f"ValidationError({self.field!r})"

try:
    raise ValidationError("email", "ada@", "missing domain")
except ValidationError as e:
    print(e)        # -> email='ada@': missing domain
    print(e.field)  # -> email
    print(repr(e))  # -> ValidationError('email')
```

### `D18-06`: `groups.py` (`Manual §22.6–22.7`, Python 3.11+)
```python
errors = []
for value in ["5", "x", "-1"]:
    try:
        n = int(value)
        if n < 0:
            raise ValueError(f"negative: {n}")
    except ValueError as e:
        e.add_note(f"while parsing {value!r}")
        errors.append(e)

try:
    raise ExceptionGroup("bad input", errors)
except* ValueError as group:
    for e in group.exceptions:
        print(e, "|", e.__notes__[0])
# -> invalid literal for int() with base 10: 'x' | while parsing 'x'
# -> negative: -1 | while parsing '-1'
```

### `D18-07`: `safe_open.py` (`Manual §23.3`)
```python
def read_config(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"{path} not found - using defaults")
        return ""
    except IsADirectoryError:
        print(f"{path} is a folder, not a file")
        return ""
    except PermissionError:
        print(f"No permission to read {path}")
        raise

read_config("missing.cfg")
# -> missing.cfg not found - using defaults
read_config(".")
# -> . is a folder, not a file  (NOTE: Windows raises PermissionError instead!)
```
