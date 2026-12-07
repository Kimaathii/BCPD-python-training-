# Module 21: Custom Exceptions, ExceptionGroups & File Errors

> **BCPD Certified Python Developer Course — Cohort 2**  
> **Classroom Source:** Week 4 • Day 18 (`D18-02`–`D18-07`)  
> **Certification Domains:** Domain 5 · Debugging & Error Handling (`15%`) & Domain 6 · File Handling (`10%`)  
> **Student Manual Reference:** `§22.2–§22.7`, `§23.3–§23.5`, `§24.2–§24.7`, `Lab 18.1` (`D18-02`–`D18-07` captured + `[Supplementary]` completion for `D18-08+`)  
> **Prerequisites:** [Module 12 (Classes)](../12-OOP-CLASSES-AND-ENCAPSULATION/README.md), [Module 18 (Exceptions Basics)](../18-EXCEPTIONS-ASSERTIONS-AND-DEBUGGING/README.md)

---

## 1. Day 18 Objectives & Agenda `[Course: D18-02]`

By the end of Day 18 (`§22.2–§24.7`), you will be able to:
1. Define custom exceptions and build a clean, shallow exception hierarchy.
2. Attach structured attributes and notes to exceptions; use `ExceptionGroup` and `except*` (**Python 3.11+**).
3. Handle `FileNotFoundError`, `PermissionError`, `IsADirectoryError`, and other `OSError` subclasses safely.
4. Choose cleanly between **EAFP** and **LBYL** error-handling idioms *(Pending `D18-08+`)*.
5. Open files with the right path, mode, and UTF-8 encoding using `with` *(Pending `D18-08+`)*.

---

## 2. Defining Custom Exceptions `[Course: D18-03 · Manual §22.2–22.3]`

Create domain-specific error types whenever built-in exceptions (`ValueError`, `RuntimeError`) are too vague for callers to handle selectively:
- **Inherit from `Exception`** — **never** directly from `BaseException` (so `except Exception:` catches your errors without swallowing `KeyboardInterrupt` / `SystemExit`).
- **End class names with `Error`:** e.g., `InsufficientFundsError`.
- **Pass a clear message** to the constructor so `str(e)` and tracebacks are immediately informative.

```python
# ORIGINAL CLASSROOM CODE (custom.py)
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

---

## 3. Designing an Exception Hierarchy `[Course: D18-04 · Manual §22.4]`

Follow the **4 Hierarchy Design Rules**:
1. **One base error:** Create a single library/domain root (`class BankError(Exception):`) so callers can catch all errors from your module cleanly.
2. **Specific error classes:** Subclass the base error for distinct failure modes (`InsufficientFundsError(BankError)`, `InvalidPINError(BankError)`).
3. **Narrow or broad handling:** Callers can handle one case specifically (`except InvalidPINError:`) or catch everything in your domain (`except BankError:`).
4. **Keep it shallow:** Two levels (`Exception` -> `BankError` -> leaf error) usually suffice; deep inheritance trees add cognitive overhead.

```python
# ORIGINAL CLASSROOM CODE (hierarchy.py)
class BankError(Exception): ...
class InsufficientFundsError(BankError): ...
class InvalidPINError(BankError): ...

try:
    raise InvalidPINError("3 failed attempts")
except BankError as e:
    print(type(e).__name__, "-", e)
# -> InvalidPINError - 3 failed attempts
```

---

## 4. Exceptions That Carry Data `[Course: D18-05 · Manual §22.3, 22.5]`

Instead of forcing callers to parse error strings with regex, attach structured attributes directly onto the exception instance:
- Store fields like `self.field`, `self.value`, `self.reason`.
- **Crucial Rule:** Always call `super().__init__(message)`! Without it, `BaseException.__new__` leaves `e.args` as raw constructor positional args (so `str(e)` prints `('email', 'ada@', 'missing domain')` — or `""` if called with keyword args / 0 positional args!).
- Override `__repr__` / `__str__` when custom formatting or logging representation is desired.

```python
# ORIGINAL CLASSROOM CODE (validation.py)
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

---

## 5. `ExceptionGroup`, `except*` & `add_note()` `[Course: D18-06 · Manual §22.6–22.7 · Python 3.11+]`

Standard `raise` aborts on the *first* failure. For batch tasks (form validation, concurrent tasks), Python `3.11+` introduces structured multi-error tools:

1. **`e.add_note(text)`:** Attaches contextual notes onto an active exception (`e.__notes__`) without replacing its class or message.
2. **`ExceptionGroup(message, errors)`:** Bundles multiple exception instances into a tree/group that can be raised together.
3. **`except* ExcType as group:`:** Splits matching exceptions out of the active `ExceptionGroup` so your handler receives a sub-group (`group.exceptions`), while any **unmatched exception types continue propagating automatically**.

```python
# ORIGINAL CLASSROOM CODE (groups.py — Python 3.11+)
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

> [!CAUTION]
> ### Exam Traps on `ExceptionGroup` & `except*`
> 1. Classic **`except ValueError:` does NOT catch** a `ValueError` wrapped inside an `ExceptionGroup`! You must use `except* ValueError:` (or catch `ExceptionGroup` itself).
> 2. You **cannot mix `except` and `except*`** clauses inside the same `try` statement — doing so raises an immediate **`SyntaxError`** at compile time.

---

## 6. Handling File Errors (`OSError` Subclasses) `[Course: D18-07 · Manual §23.3]`

`FileNotFoundError`, `IsADirectoryError`, and `PermissionError` are all subclasses of **`OSError`**. Always place specific subclasses *before* broader `OSError` handlers, and decide cleanly whether to **recover** (return safe defaults) or **re-raise** (`raise`) so the caller knows access was denied.

```python
# ORIGINAL CLASSROOM CODE (safe_open.py)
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
# -> . is a folder, not a file  (Linux/macOS only!)
```

> [!WARNING]
> ### Cross-Platform Windows Trap (`PermissionError` vs `IsADirectoryError`)
> As explicitly flagged on Slide 7: **On Windows, calling `open(".")` on a directory raises `PermissionError` instead of `IsADirectoryError`!** Because `safe_open.py` re-raises inside `except PermissionError:`, calling `read_config(".")` verbatim on Windows propagates `PermissionError` rather than returning `""`. For portable directory guards, inspect `os.path.isdir(path)` or check `IsADirectoryError` / `PermissionError` explicitly.

---

## 7. `OSError` & `errno` Inspection `[Supplementary — Agenda §23.4]`

When OS-level file errors occur, `OSError` attaches numeric POSIX codes via `.errno` and Python's standard `errno` module (`import errno`):
- `e.errno == errno.ENOENT` (`2`): No such file or directory (`FileNotFoundError`)
- `e.errno == errno.EACCES` (`13`): Permission denied (`PermissionError`)
- `e.errno == errno.EEXIST` (`17`): File already exists (`FileExistsError`, e.g. mode `'x'`)
- `e.errno == errno.EISDIR` (`21`): Is a directory (`IsADirectoryError`)

```python
import errno

try:
    open("no_such_file.txt", "r", encoding="utf-8")
except OSError as e:
    if e.errno == errno.ENOENT:
        print("Handled missing file via errno.ENOENT:", e.strerror)
```

---

## 8. EAFP vs. LBYL Coding Styles `[Supplementary — Agenda §23.5]`

Python strongly favors **EAFP** over **LBYL**, especially in concurrent or filesystem code where state can change between check and execution (**TOCTOU race condition**):

| Style | Meaning | Code Pattern | Pros / Cons |
|:---|:---|:---|:---|
| **LBYL** | *Look Before You Leap* | `if os.path.exists(p): f = open(p)` | Familiar from C/JS; **race-condition risk** (file deleted between `exists()` and `open()`). |
| **EAFP** | *Easier to Ask for Forgiveness than Permission* | `try: with open(p) as f: ... except FileNotFoundError: ...` | **Pythonic standard**; atomic OS open, handles errors cleanly in one place, zero race window. |

---

## 9. Text vs. Binary, Paths, `open()` Modes & Encoding `[Supplementary — Agenda §24.2–§24.7]`

1. **Text vs. Binary Files (`§24.2`):**
   - Text mode (`"r"`, `"w"`): Decodes bytes $\leftrightarrow$ `str` using specified `encoding=` and normalizes line endings (`\r\n` $\leftrightarrow$ `\n`).
   - Binary mode (`"rb"`, `"wb"`): Reads/writes raw `bytes` verbatim with zero newline translation and **no `encoding=` argument** (passing `encoding=` in binary mode raises `ValueError: binary mode doesn't take an encoding argument`!).
2. **Absolute vs. Relative Paths (`§24.3`):**
   - **Absolute:** Anchored at filesystem root (`C:\Users\...\app.txt` on Windows, `/etc/hosts` on POSIX); `Path(p).is_absolute()`.
   - **Relative:** Resolved against `os.getcwd()` (`data/scores.csv`, `../config.json`). Always resolve robustly via `Path(__file__).resolve().parent / "config.json"`.
3. **`open()` Access Modes (`§24.6`):**
   - `'r'` (read, errors if missing), `'w'` (write, creates/truncates immediately), `'a'` (append to end), `'x'` (exclusive create — raises `FileExistsError` if file exists!), `'+'` read+write modifier (`'r+'`, `'w+'`). *(See full matrix in [Module 09](../09-SUPPLEMENTARY-BRIDGES/README.md)).*
4. **Encoding & `with` Statement (`§24.7`):**
   - Always specify **`encoding="utf-8"`** on text opens — Windows defaults to legacy `cp1252`, raising `UnicodeEncodeError` / `UnicodeDecodeError` on symbols like `₦`, `é`, or emojis.
   - Always wrap file handles in **`with open(...) as f:`** so `f.__exit__()` closes the OS descriptor even when an exception occurs mid-read.

---

## 10. Lab 18.1 — Safe File Reader With Custom Errors `[Supplementary — Agenda Lab 18.1]`

Combines Day 18 concepts (`custom exceptions` + `OSError` + `EAFP` + `encoding="utf-8"` + `with`):
1. Define domain hierarchy `FileReaderError(Exception)` $\rightarrow$ `MissingSourceError`, `DirectoryTargetError`, `CorruptEncodingError`.
2. Wrap `open(path, "r", encoding="utf-8")` in an EAFP `try...except` converting:
   - `FileNotFoundError` $\rightarrow$ `raise MissingSourceError(...) from e`
   - `IsADirectoryError` / Windows `PermissionError` on dir $\rightarrow$ `raise DirectoryTargetError(...) from e`
   - `UnicodeDecodeError` $\rightarrow$ `raise CorruptEncodingError(...) from e`
