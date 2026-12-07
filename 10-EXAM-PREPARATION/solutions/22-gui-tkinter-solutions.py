"""
Module 22 Reference Solutions: GUI Programming with Tkinter
Classroom Reference: Week 4 • Day 21 (Manual §29.1–30.2)
Target: Python 3.10+ (Verified on Python 3.15.2)
"""

import tkinter as tk
from typing import Tuple


def build_counter_widget_pair_solution(parent: tk.Misc) -> Tuple[tk.Label, tk.Button, tk.Button]:
    state = {"count": 0}
    label = tk.Label(parent, text="0")
    label.pack()

    def increment():
        state["count"] += 1
        label.config(text=str(state["count"]))

    def reset():
        state["count"] = 0
        label.config(text="0")

    inc_btn = tk.Button(parent, text="+1", command=increment)
    inc_btn.pack()
    rst_btn = tk.Button(parent, text="Reset", command=reset)
    rst_btn.pack()
    return label, inc_btn, rst_btn


def parse_entry_age_solution(entry: tk.Entry, output_label: tk.Label) -> bool:
    try:
        age = int(entry.get().strip())
        if age <= 0:
            raise ValueError("non-positive")
        output_label.config(text=f"Valid age: {age}")
        entry.delete(0, tk.END)
        return True
    except ValueError:
        output_label.config(text="Invalid age")
        return False


def main():
    try:
        root = tk.Tk()
    except tk.TclError:
        print("Module 22 solutions skipped live Tk check (headless).")
        return

    root.withdraw()
    try:
        lbl, inc, rst = build_counter_widget_pair_solution(root)
        inc.invoke()
        assert lbl.cget("text") == "1"
        rst.invoke()
        assert lbl.cget("text") == "0"

        e = tk.Entry(root)
        out = tk.Label(root)
        e.insert(0, "18")
        assert parse_entry_age_solution(e, out) is True
        assert out.cget("text") == "Valid age: 18"
    finally:
        root.destroy()

    print("Module 22 solutions self-test PASSED.")


if __name__ == "__main__":
    main()
