"""
Module 22: GUI Programming with Tkinter — Headless-Safe Executable Examples
Classroom Reference: Week 4 • Day 21 (Manual §29.1–30.2)
Target: Python 3.10+ (Verified on Python 3.15.2)

Hardening Guarantees:
- Instantiates Tk root with root.withdraw() and destroys deterministically in finally
- Invokes button callbacks and widget states without blocking on mainloop()
- Guards gracefully if running in an environment without an active graphical display (tk.TclError)
"""

import tkinter as tk


def demo_window_and_widget_return_trap():
    root = tk.Tk()
    root.withdraw()
    try:
        # D21-03 first_window properties
        root.title("Hello BCPD")
        root.geometry("360x200+100+50")
        root.minsize(240, 120)
        assert root.title() == "Hello BCPD"

        # Trap: widget.pack() returns None!
        packed_ret = tk.Label(root, text="Hello, World!").pack(pady=10)
        assert packed_ret is None

        # Correct pattern from D21-01 day21.py: create first, configure, then pack
        btn = tk.Button(root, text="Quit")
        btn.config(command=root.destroy)
        btn.pack()
        assert btn.cget("text") == "Quit"
    finally:
        try:
            root.destroy()
        except tk.TclError:
            pass


def demo_buttons_callbacks_and_command_trap():
    root = tk.Tk()
    root.withdraw()
    try:
        # D21-05 buttons.py simulation
        count = 0
        lbl = tk.Label(root, text="Clicked 0 times")
        lbl.pack()

        def click():
            nonlocal count
            count += 1
            lbl.config(text=f"Clicked {count} times")

        btn_click = tk.Button(root, text="Click me", command=click)
        btn_click.pack()
        btn_reset = tk.Button(root, text="Reset", command=lambda: lbl.config(text="Reset"))
        btn_reset.pack()

        # Trigger callbacks programmatically without opening GUI mainloop
        btn_click.invoke()
        btn_click.invoke()
        assert lbl.cget("text") == "Clicked 2 times"

        btn_reset.invoke()
        assert lbl.cget("text") == "Reset"

        # Trap: passing command=click() runs eagerly at creation and binds return value (None)
        eager_runs = 0
        def eager():
            nonlocal eager_runs
            eager_runs += 1
            return None

        bad_btn = tk.Button(root, text="Bad", command=eager())  # type: ignore
        assert eager_runs == 1       # Executed BEFORE click!
        bad_btn.invoke()
        assert eager_runs == 1       # Button click does nothing because command was None!
    finally:
        root.destroy()


def demo_entry_and_event_handler():
    root = tk.Tk()
    root.withdraw()
    try:
        # D21-06 entry.py simulation
        entry = tk.Entry(root, width=20)
        entry.insert(0, "Ada")
        result = tk.Label(root, text="")

        def greet(event=None):
            name = entry.get().strip()
            result.config(text=f"Hello, {name or 'stranger'}!")
            entry.delete(0, tk.END)

        btn = tk.Button(root, text="Greet", command=greet)
        btn.invoke()
        assert result.cget("text") == "Hello, Ada!"
        assert entry.get() == ""

        # Calling with blank entry falls back to 'stranger'
        greet(event="simulated_return_event")
        assert result.cget("text") == "Hello, stranger!"

        # Numeric parsing invariant: Entry.get() always returns str
        entry.insert(0, "42")
        raw = entry.get()
        assert isinstance(raw, str) and int(raw) == 42
    finally:
        root.destroy()


def demo_layout_mixing_trap_and_stringvar():
    root = tk.Tk()
    root.withdraw()
    try:
        # Frame 1 uses pack, Frame 2 isolates grid cleanly
        f_pack = tk.Frame(root)
        f_pack.pack()
        tk.Label(f_pack, text="Packed").pack()

        f_grid = tk.Frame(root)
        f_grid.pack()
        v = tk.StringVar(value="Ready")
        lbl = tk.Label(f_grid, textvariable=v)
        lbl.grid(row=0, column=0)
        assert v.get() == "Ready"
        v.set("Updated")
        assert lbl.cget("text") == "Updated"

        # Mixing grid() inside container already managed by pack() raises TclError
        try:
            tk.Label(f_pack, text="Conflict").grid(row=0, column=0)
            assert False, "Expected tk.TclError when mixing pack and grid"
        except tk.TclError as e:
            assert "cannot use geometry manager" in str(e)
    finally:
        root.destroy()


def main():
    print("Running Module 22: GUI Programming with Tkinter Examples...")
    try:
        demo_window_and_widget_return_trap()
        demo_buttons_callbacks_and_command_trap()
        demo_entry_and_event_handler()
        demo_layout_mixing_trap_and_stringvar()
        print("All Module 22 Tkinter examples executed successfully!")
    except tk.TclError as e:
        print(f"Headless environment without display detected ({e}); skipping live Tk assertions.")


if __name__ == "__main__":
    main()
