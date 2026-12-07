# Module 22: GUI Programming with Tkinter — Widgets, Layout & Events

> **BCPD Certified Python Developer Course — Cohort 2**  
> **Classroom Source:** Week 4 • Day 21 • Thursday 3 Dec 2026 (`D21-01`, `D21-03`–`D21-06` + `[Supplementary]` `§29.4`, `§30.1–30.2`)  
> **Certification Domain:** Domain 7 · GUI Programming (`10%`)  
> **Student Manual Reference:** Day 29 (`§29.1–§29.4`) + Day 30 (`§30.1–§30.2`)  
> **Prerequisites:** Modules `08` (Functions & Lambdas), `12` (Classes), `18` (`try/except ValueError`)

---

## 1. Module Overview `[Course: D21-01]`

**Course Scope:** Build windows from widgets, lay them out with `pack` and `grid`, and respond to clicks and keys with callbacks, events, variables, menus, and dialogs.

```python
# ORIGINAL CLASSROOM CODE (day21.py — D21-01)
import tkinter as tk

root = tk.Tk()
root.title("Day 21")
btn = tk.Button(root, text="Quit")
btn.config(command=root.destroy)
btn.pack(padx=20, pady=20)
root.mainloop()
```

---

## 2. Your First Window `[Course: D21-03 · Manual §29.2]`

- **Python 3 vs. Python 2 Name:** Always write `import tkinter as tk` (lowercase `tkinter`). Python 2 used capitalized `Tkinter`.
- **Single Root Rule:** `root = tk.Tk()` initializes the Tcl/Tk interpreter and creates the main application window — **one root window per program** (for pop-up secondary windows, use `tk.Toplevel(root)`!).
- **Window Configuration Methods:**
  - `root.title("Hello BCPD")`: Sets title bar text.
  - `root.geometry("360x200+100+50")`: Format `"widthxheight+x_offset+y_offset"`.
  - `root.resizable(False, False)`: Locks horizontal/vertical resizing.
  - `root.minsize(240, 120)`: Minimum allowed dimensions.
- **Event Loop Placement:** `root.mainloop()` **always comes last** — it blocks waiting for OS UI events; code placed after `mainloop()` does not execute until the window closes!
- **Install Test:** Verify Tkinter works locally via `python -m tkinter`.

```python
# ORIGINAL CLASSROOM CODE (first_window.py — D21-03)
import tkinter as tk

root = tk.Tk()
root.title("Hello BCPD")
root.geometry("360x200+100+50")
# width x height + x + y
root.minsize(240, 120)

label = tk.Label(root, text="Hello, World!", font=("Arial", 16))
label.pack(pady=40)

root.mainloop()  # hands control to Tkinter
```

---

## 3. Core Widgets & Parent Hierarchy `[Course: D21-04 · Manual §29.3]`

> **Golden Rule:** Every widget's **first argument** is its parent container (`root` or a `tk.Frame`), establishing the visual widget tree.

| Widget | Purpose | Key Options / Methods |
|:---|:---|:---|
| `tk.Label` | Display read-only text or image | `text`, `font`, `fg`, `bg`, `image` |
| `tk.Button` | Trigger a callback function on click | `text`, `command`, `state` (`"normal"` / `"disabled"`) |
| `tk.Entry` | Single-line text input | `.get()`, `.insert()`, `.delete()`, `show="*"` |
| `tk.Text` | Multi-line text area | `.get("1.0", "end")`, `.insert()` |
| `tk.Frame` | Rectangular container grouping widgets | `padx`, `pady`, `bg` |
| `tk.Checkbutton` / `tk.Radiobutton` | On/off toggle or one-of-many selection | `variable`, `value` |
| `tk.Listbox` | Scrollable list of selectable strings | `.insert()`, `.curselection()` |
| `tk.Canvas` | Vector drawing surface | `.create_line()`, `.create_oval()` |

---

## 4. Buttons & Callbacks `[Course: D21-05 · Manual §29.3]`

- **`command=` Requires a Callable Reference:** Pass `command=click` (function object), **NOT** `command=click()`. Passing parentheses invokes the function **immediately once during widget creation** and sets `command=None`, leaving the button dead when clicked!
- **Passing Arguments:** Wrap calls in a `lambda`: `command=lambda: add(5)` *(remember late-binding loop traps from Module 08: `lambda n=i: add(n)` inside loops!)*.
- **UI Responsiveness:** Callbacks run synchronously on the event-loop thread — keep them short so the window never freezes.
- **Disabling Buttons:** Set `state="disabled"` (or `btn.config(state="disabled")`).

```python
# ORIGINAL CLASSROOM CODE (buttons.py — D21-05)
import tkinter as tk

count = 0
def click():
    global count
    count += 1
    label.config(text=f"Clicked {count} times")

root = tk.Tk()
label = tk.Label(root, text="Clicked 0 times")
label.pack(pady=10)
tk.Button(root, text="Click me", command=click).pack()
tk.Button(root, text="Reset",
          command=lambda: label.config(text="Reset")).pack()
tk.Button(root, text="Quit", command=root.destroy).pack()
root.mainloop()
```

> [!WARNING]
> Notice `.pack()` returns **`None`**! Never write `btn = tk.Button(...).pack()` if you plan to call `btn.config(...)` later — `btn` will be `None` and raise `AttributeError`! Create first (`btn = tk.Button(...)`), then call `btn.pack()` on a separate line (as shown in `day21.py`).

---

## 5. `Entry`: Reading, Modifying & Binding Events `[Course: D21-06 · Manual §29.3]`

- **`entry.get()` Always Returns `str`:** Just like `input()`, numeric values must be parsed with `int()` / `float()` inside `try / except ValueError:`.
- **`insert` & `delete` Use Position Indexes:**
  - `entry.insert(0, "Ada")` inserts at character index `0`.
  - `entry.delete(0, tk.END)` clears all text from index `0` to end.
- **Password Masking:** `tk.Entry(root, show="*")` masks typed characters visually.
- **Keyboard Event Binding (`.bind()`):** When binding `entry.bind("<Return>", greet)`, Tkinter automatically passes an **`Event` object** as the positional argument! Defining `def greet(event=None):` allows the **same function** to work for *both* `<Return>` key events (receiving `event`) and `Button(command=greet)` clicks (receiving zero args)!

```python
# ORIGINAL CLASSROOM CODE (entry.py — D21-06)
import tkinter as tk

def greet(event=None):
    name = entry.get().strip()
    result.config(text=f"Hello, {name or 'stranger'}!")
    entry.delete(0, tk.END)     # clear the box

root = tk.Tk()
tk.Label(root, text="Name:").pack(side="left", padx=5)
entry = tk.Entry(root, width=20)
entry.insert(0, "Ada")          # default text
entry.pack(side="left")
entry.bind("<Return>", greet)   # Enter key
tk.Button(root, text="Greet", command=greet).pack(side="left")
result = tk.Label(root, text="")
result.pack(side="left", padx=5)
root.mainloop()
```

---

## 6. Layout Managers, Variables, Menus & Dialogs `[Supplementary — §29.4, §30.1–30.2]`

### Geometry Managers (`pack`, `grid`, `place`)
1. **`pack()`:** Stacks widgets along sides (`side="top"|"left"`, `fill="x"|"both"`, `expand=True`, `padx`/`pady`). Simple linear toolbars/forms.
2. **`grid(row=r, column=c)`:** Places widgets in a spreadsheet-like table (`sticky="ew"`, `columnspan=`). Best for structured forms.
3. **`place(x=..., y=...)`:** Absolute or relative `(relx, rely)` coordinates; rarely responsive across DPI/resizing.

> [!CAUTION]
> **Mixing `pack()` & `grid()` Trap:** Never use `pack()` and `grid()` on different children inside the **same parent container** — Tkinter raises `tk.TclError: cannot use geometry manager grid inside . which already has slaves managed by pack`! Put one group inside a child `tk.Frame` first.

### Control Variables (`StringVar`, `IntVar`, `BooleanVar`)
- Special observable Tkinter wrappers (`var = tk.StringVar(value="init")`) synced automatically to `Label(textvariable=var)`, `Entry(textvariable=var)`, or `Checkbutton(variable=var)`.
- Read/update via `var.get()` and `var.set("new")`.
- **Trap:** Creating a `tk.StringVar()` **before** `tk.Tk()` exists raises `RuntimeError: Too early to create variable: no default root window`!

### Menus & Dialogs (`§30.1–30.2`)
- **Menus:** Create `menubar = tk.Menu(root)`, add submenus with `menubar.add_cascade(label="File", menu=file_menu)`, attach via `root.config(menu=menubar)`.
- **Standard Dialogs (separate submodules!):** `from tkinter import messagebox, filedialog` — e.g. `messagebox.showinfo("Done", "Saved")`, `messagebox.askyesno(...)`, `filedialog.askopenfilename(...)` *(note: importing `tkinter` alone may not auto-import submodules without explicit `from tkinter import messagebox`)*.
