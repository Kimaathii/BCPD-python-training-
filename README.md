# BCPD Python Certification — Structured Learning & Exam Prep System

Welcome to your reconstructed, exam-focused Python learning environment built from your **BCPD Cohort 2** classroom materials (`Week 1, Week 2 & Week 3, Days 1–13`).

> **Preservation Guarantee:** All concepts, code snippets, and quizzes from the initial 79 classroom slides, Day 5 & 6 slides, Week 2 Day 8 & Day 9 slides, Day 9 extensions & Day 10 slides, Day 11 slides (`Polymorphism, Overloading & OOP Design`), and latest Day 13 slides (`Modules Part 1: Imports, sys, math & random`) are 100% extracted, verified, and preserved with complete provenance citations.

---

## How to Study With This System

1. **Follow the Dependency Order (`01` → `15`)**, not the fragmented slide capture order.
   - Read each module's `README.md` first (conceptual foundation → mental models → original vs. corrected code → line-by-line walkthrough → step-by-step tracing → pitfalls → MCQs).
2. **Run and Modify `examples.py`** in each module (`Python 3.10+` required for `f"{x=}"`, `match-case`, and union type hints).
   - Classroom code is always preserved verbatim as `ORIGINAL CLASSROOM CODE`; fixed or guarded versions are kept separate as `CORRECTED / IMPROVED CODE`.
3. **Attempt `exercises.py` Before Checking Solutions.**
   - Every module has progressive Level 1–4 exercises. Solutions are stored separately under `10-EXAM-PREPARATION/solutions/` so you test your own reasoning first.
4. **Drill Exam Traps (`10-EXAM-PREPARATION/`).**
   - Review the instructor's Knowledge Checks (Days 1–11, Day 13), output-prediction sheets, common-mistakes cheat sheet, and 59+ MCQ traps.

---

## Provenance Tags Used Everywhere

| Tag | Meaning |
|---|---|
| `[Course: IMG-XX]` | Directly verified from initial classroom deck `IMG-01`–`IMG-79` (see [Screenshot Inventory](./00-COURSE-MAP/screenshot-inventory.md)) |
| `[Course: D5-XX / D6-XX]` | Directly verified from the Day 5 & Day 6 presentation deck (see [Day 5 & 6 Inventory](./00-COURSE-MAP/day5-day6-new-inventory.md)) |
| `[Course: D8-XX / D9-XX]` | Directly verified from Week 2 Day 8 & Day 9 presentation deck (see [Day 8 & 9 Inventory](./00-COURSE-MAP/day8-day9-new-inventory.md)) |
| `[Course: D9-EXT-XX]` | Directly verified from Day 9 Extensions (UML class design, dynamic attributes, lifecycle destructor `__del__`, Lab 9.1 BankAccount) |
| `[Course: D10-XX]` | Directly verified from Week 2 Day 10 presentation deck (Inheritance, `super()`, method overriding, `isinstance`/`issubclass`, MRO, C3 linearization, ABCs, dataclasses) |
| `[Course: D11-XX]` | Directly verified from Week 2 Day 11 presentation deck (Polymorphism, Duck Typing, Operator Overloading, singledispatch, `__slots__`, OOP Design & SRP) |
| `[Course: D13-XX]` | Directly verified from Week 3 Day 13 presentation deck (Modules Part 1: Imports, `sys.path`, `sys`, `math`, `random` vs `secrets`, Lab 13.1) |
| `[Course: D5-REV-XX]` | Directly verified from List methods, grid 2D trap, and string formatting review slides |
| `[Reconstructed Key]` | Verified answer key reconstructed where the instructor's Answers slide was missing (Day 2 Knowledge Check, `IMG-30`) |
| `[Supplementary]` | Foundational explanation, edge case, or exam-style drill added to resolve a gap or blindspot |

---

## System Map & Extraction Progress Tracker

| Module / Hub | Focus | Source Coverage | Build Status |
|---|---|---|---|
| [00-COURSE-MAP](./00-COURSE-MAP/screenshot-inventory.md) | Master inventories (`79` initial + `16` Day 5/6 + `34` Day 8/9 + `14` Day 9ext/10 + `20` Day 10fin/11 + `17` Day 13 files), Day 1–13 outline, dependency graph | `IMG-01`–`IMG-79`, `D5-01`–`D6-11`, `D8-01`–`D9-11`, `D9-EXT-01`–`D10-15`, `D11-01`–`D11-08`, `D13-01`–`D13-14` | **Complete** |
| [01-FOUNDATIONS-AND-ENV](./01-FOUNDATIONS-AND-ENV/README.md) | BCPD overview, CPython pipeline, `venv`/`pip`, PEP 8, `print`/`input`, Lab 1 | Day 1 + `IMG-56` | **Complete** |
| [02-TYPES-VARIABLES-AND-TRUTHINESS](./02-TYPES-VARIABLES-AND-TRUTHINESS/README.md) | Naming, bases/conversions, floats/`round()`, truthiness, `==` vs `is` | Day 2 (`§2.1–2.8, §2.26–2.31`) + `IMG-32` | **Complete** |
| [03-OPERATORS-AND-BITWISE](./03-OPERATORS-AND-BITWISE/README.md) | Arithmetic (`/`, `//`, `%`), precedence, `:=`, bitwise & flags, Lab 2.1 | Day 2 (`§2.22–2.29`, Beyond Manual) | **Complete** |
| [04-CONDITIONALS-AND-LOGIC](./04-CONDITIONALS-AND-LOGIC/README.md) | Comparisons, `if`/`elif`/`else`, ternary, short-circuit, `match-case` | Day 3 (`§3.2–3.20`) | **Complete** |
| [05-LOOPS-AND-ITERATION](./05-LOOPS-AND-ITERATION/README.md) | `while`, `for`, `range`/`enumerate`/`zip`, `iter`/`next`, loop `else`, Big-O, traps, Lab 3 | Day 3 (`§4.1–4.27`) + `IMG-55` | **Complete** |
| [06-STRINGS-AND-FORMATTING](./06-STRINGS-AND-FORMATTING/README.md) | Literals/escapes/slicing, methods, `is...`, `%`/`format()`/f-strings, interning, Lab 4.1 | Day 2 (`§2.11–2.21`) + Day 4 (`§5.8–5.25`) + `D5-REV-02, 09` | **Complete** |
| [07-LISTS-STRUCTURES-AND-COMPREHENSIONS](./07-LISTS-STRUCTURES-AND-COMPREHENSIONS/README.md) | Lists, methods, `sorted()` vs `.sort()`, 2D trap, `combine.py`, `gotchas.py`, Big-O costs, comprehensions | Day 4 (`§5.1–5.6`), Day 5 (`§6.1–6.6`), Day 6 (`§7.1–7.5`) + `D5-REV-01, 07, 08` | **Complete** |
| [08-FUNCTIONS-AND-SCOPE](./08-FUNCTIONS-AND-SCOPE/README.md) | `def`/calls, mutable default trap, `*args`/`**kwargs`, LEGB, `nonlocal`, `map`/`filter`/`reduce`, recursion | Day 5 (`functions.py`, `defaults.py`, `varargs.py`, `scope.py`) + Day 6 (`functional.py`, `recursion.py`) | **Complete** |
| [09-SUPPLEMENTARY-BRIDGES](./09-SUPPLEMENTARY-BRIDGES/README.md) | Object-reference model, module imports, `try`/`except` Week 1–3 bridge | Previewed across `IMG-02, 11, 22, 45, 67, 76, 79` | **Complete** |
| [11-TUPLES-DICTS-AND-SETS](./11-TUPLES-DICTS-AND-SETS/README.md) | Tuples, `namedtuple`, dicts, hashability, collision trap, `Counter`/`defaultdict`, set algebra, selection matrix | Day 8 (`§8.1–8.8`, `§9.1–9.9`) + `D8-01` to `D8-14` | **Complete** |
| [12-OOP-CLASSES-AND-ENCAPSULATION](./12-OOP-CLASSES-AND-ENCAPSULATION/README.md) | Classes, `__init__`, `self`, methods, class vs instance attributes, shared mutable trap, dunders, encapsulation, `@property`, UML design, lifecycle `__del__` | Day 9 (`§10.1–10.10`) + `D9-01` to `D9-11` + `D9-EXT-01` to `04` | **Complete** |
| [13-OOP-INHERITANCE-AND-MRO](./13-OOP-INHERITANCE-AND-MRO/README.md) | Inheritance (IS-A), 6 inheritance types, `super()`, method overriding, shared template polymorphism, `isinstance`/`issubclass`, MRO (C3 linearization), ABCs, mixins, dataclasses | Day 10 (`§11.1–11.10`) + `D10-01` to `D10-15` | **Complete** |
| [14-OOP-POLYMORPHISM-AND-DESIGN](./14-OOP-POLYMORPHISM-AND-DESIGN/README.md) | Polymorphism, duck typing (`duck.py`), operator overloading (`vector.py`, `__rmul__`, `@total_ordering`), singledispatch, memory optimization & data hiding with `__slots__` (`slots.py`), SOLID SRP/LSP, Lab 11.1 Matrix | Day 11 (Manual Day 12 `§12.1–12.6` + Day 13 `§13.1–13.5`) + `D11-01` to `D11-08` | **Complete** |
| [15-MODULES-SYS-MATH-AND-RANDOM](./15-MODULES-SYS-MATH-AND-RANDOM/README.md) | Domain 4 (15% exam weight): Import styles, `sys.modules` caching, `sys.path` search order, 4 import pitfalls, `sys` runtime hooks, `math` precision favourites, `random` distributions, PRNG vs `secrets`, Lab 13.1 Dice & Password CLI | Day 13 (Manual Day 14 `§14.1–14.6`) + `D13-01` to `D13-14` | **Complete** |
| [16-REGEX-DATETIME-AND-CUSTOM-MODULES](./16-REGEX-DATETIME-AND-CUSTOM-MODULES/README.md) | Domain 4 (15% exam weight): Regular expressions (`re.search`, `match`, `fullmatch`, `findall`, `sub`, `split`), named groups, greedy vs lazy, `time` benchmarking, `datetime` 4 classes & arithmetic, custom module guards, Lab 14.1 Validators & Countdown Timer | Day 14 (Manual Day 15 `§15.1–15.4`) + `D14-01` to `D14-07` | **Complete** |
| [17-NUMPY-PACKAGES-AND-OS](./17-NUMPY-PACKAGES-AND-OS/README.md) | Domain 4 (15% exam weight): NumPy arrays, slicing views vs copies, axis reductions, packages, `pip`/`venv`, `os` basics, Lab 15.1 Pixel arrays | Day 15 (`§16.1–19.6`) + `D15-01` to `D15-03` | **Complete** |
| [18-EXCEPTIONS-ASSERTIONS-AND-DEBUGGING](./18-EXCEPTIONS-ASSERTIONS-AND-DEBUGGING/README.md) | Domain 5 (15% exam weight): Error taxonomy, `BaseException` tree, `try/except/else/finally`, propagation, `raise ... from e`/`None`, `assert` invariants & tuple trap | Day 16 (`§20.1–21.12`) | **Complete** |
| [19-LOGGING-DEBUGGING-AND-FILES](./19-LOGGING-DEBUGGING-AND-FILES/README.md) | Domain 5/6 Bridge: Tracebacks (`sys.exc_info`, `traceback`), `logging` thresholds, `pdb` commands, `seek`/`tell`, directory ops, `os.walk` pruning, `shutil`, `glob`, Lab 19.1 | Day 19 (`§22.8–22.10`, `§25.2–25.10`) + `D19-02`–`D19-16` | **Complete** |
| [20-CSV-JSON-BINARY-AND-PICKLE](./20-CSV-JSON-BINARY-AND-PICKLE/README.md) | Domain 6 (10% exam weight): CSV parsing/writing, `DictReader`/`DictWriter`, `extrasaction`, `newline=""` trap, custom dialects & row validation *(Pending `D20-06+`: JSON, `struct`, `pickle`, `gzip`)* | Day 20 (`§26.1–27.1`) + `D20-01`–`D20-05` | **Phase 1 (CSV)** |
| [21-CUSTOM-EXCEPTIONS-GROUPS-AND-FILE-ERRORS](./21-CUSTOM-EXCEPTIONS-GROUPS-AND-FILE-ERRORS/README.md) | Domain 5/6 Bridge: Custom `Error` subclasses, 2-level hierarchies, data-carrying `__repr__`, `ExceptionGroup`/`except*`/`add_note()` (`3.11+`), `OSError` file errors + Windows `PermissionError` trap *(Pending `D18-08+`)* | Day 18 (`§22.2–22.7`, `§23.3`) + `D18-02`–`D18-07` | **Phase 1 Complete** |
| [10-EXAM-PREPARATION](./10-EXAM-PREPARATION/instructor-knowledge-checks.md) | Knowledge Checks, Traps Encyclopedia (98+ verified traps), Function/Error Bank, Functional Guide, MCQ trap bank, output drills, checklist, separated solutions | Days 1–11, 13–14, 16, 19 Quizzes + `98+` Verified Traps + Sanfoundry map | **Complete** |

---

## Central Exam Preparation Hub Navigation

Quick access to all assessment, trap analysis, and drill documents in `10-EXAM-PREPARATION/`:

1. **[Master Exam Traps Encyclopedia](./10-EXAM-PREPARATION/MASTER-EXAM-TRAPS-ENCYCLOPEDIA.md)**: **The Comprehensive Trap Encyclopedia** across all 21 curriculum domains (`98+` verified pitfalls with CPython internals, bait vs. reality analysis, antidotes, and 60-second quick radar table).
2. **[Master Function, Method & Error Bank](./10-EXAM-PREPARATION/MASTER-FUNCTION-AND-ERROR-BANK.md)**: Behavioral return archetypes, argument signatures, JS-to-Python cognitive bridge, and 10-exception autopsy.
3. **[Master Functional Programming Guide](./10-EXAM-PREPARATION/MASTER-FUNCTIONAL-PROGRAMMING-GUIDE.md)**: Comprehensions, lazy generators, lambdas, late-binding fixes, and `functools`.
4. [Instructor Knowledge Checks](./10-EXAM-PREPARATION/instructor-knowledge-checks.md): **All classroom MCQs (Days 1–11, 13, 16, 19)** with verified answer keys, detailed explanations, and distractor analyses.
5. [MCQ Traps Bank](./10-EXAM-PREPARATION/mcq-traps-bank.md): **59 high-yield certification trap questions** across all syllabus domains.
6. [Output Prediction Drills](./10-EXAM-PREPARATION/output-prediction-drills.md): 7 whiteboard & mental trace drills with line-by-line trace tables.
7. [Sanfoundry Practice Sets](./10-EXAM-PREPARATION/sanfoundry-practice-sets.md): 7 curated problem sets referenced in instructor summaries (`IMG-31`, `IMG-49`) and Days 8, 9, 10, 11, 13.
8. [Common Mistakes Cheat Sheet](./10-EXAM-PREPARATION/common-mistakes-cheat-sheet.md): Category F quick reference ("Don't Do This" ➔ "Do This Instead").
9. [Revision Checklist](./10-EXAM-PREPARATION/revision-checklist.md): 14-section comprehensive readiness self-assessment checklist.
10. [Separated Solutions](./10-EXAM-PREPARATION/solutions/): Clean reference implementations for all module exercises (Modules `01–09`, `11–21`).

---

## Runtime & Master Verification Suite

To verify the entire curriculum system from your terminal:

```powershell
$py = "C:\Users\kimat\AppData\Local\Python\pythoncore-3.15-64\python.exe"
& $py "c:\Users\kimat\Downloads\class screenshots\BCPD-PYTHON-PREPARATION\test_all.py"
```

- **Target Python Version:** **Python 3.11+** recommended (`3.10+` for Modules `01–20`; `3.11+` required for Module `21` `ExceptionGroup`/`except*`/`add_note()`; verified locally on **Python 3.15.2**).
- **Test Results:** **63 / 63 test suites passing (100% success rate)** across all 20 module example suites, 20 exercise suites, traps verification suite, functional mastery suite, function & error bank verification suite, and 20 solution runners.
