"""Calculator tab. Uses calculator.input_rules for typing rules."""

import tkinter as tk
from tkinter import ttk

from calculator import input_rules as rules
from calculator.engine import Calculator
from calculator.errors import CalculatorError
from calculator.parser import evaluate

TOP_ROW = ["sin(", "cos(", "tan(", "log(", "sqrt(", "ln(", "C", "AC"]
EXTRA_ROW = ["Deg", "x\u00b2", "x\u00b3", "1/x", "n!"]
INSERT_TEXT = {"x\u00b2": "^2", "x\u00b3": "^3", "1/x": "1/(", "n!": "!"}
CONST_ROW = ["pi", "e", "(", ")", "mod"]
BUTTONS = [
    ["7", "8", "9", "/", "^"],
    ["4", "5", "6", "*", "%"],
    ["1", "2", "3", "-", "\u232b"],
    ["0", ".", "=", "+", "+/-"],
]


def style_for(text):
    if text in ("C", "AC", "\u232b"):
        return "Danger.TButton"
    if text == "=":
        return "Success.TButton"
    if text in ("+", "-", "*", "/", "^", "%", "mod"):
        return "Warning.TButton"
    if text in TOP_ROW or text in EXTRA_ROW or text in ("pi", "e"):
        return "Info.TButton"
    if text in ("(", ")", "+/-"):
        return "Secondary.TButton"
    return "Primary.TButton"


class CalculatorFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.calc = Calculator()
        self.last_answer = ""
        self.just_evaluated = False
        self.var = tk.StringVar()
        self.message = tk.StringVar()

        self.entry = tk.Entry(self, textvariable=self.var, font=("Consolas", 24),
                              justify="right", relief="flat", bd=8,
                              validate="key",
                              validatecommand=(self.register(self.limit_length), "%P"))
        self.entry.pack(fill="x", padx=12, pady=(12, 2))
        self.entry.bind("<Key>", self.on_key)
        self.entry.bind("<Return>", lambda _e: self.press("=") or "break")
        self.entry.bind("<KP_Enter>", lambda _e: self.press("=") or "break")
        self.entry.bind("<Escape>", lambda _e: self.press("AC") or "break")
        self.entry.bind("<<Paste>>", self.on_paste)
        self.entry.focus_set()

        self.message_label = ttk.Label(self, textvariable=self.message, foreground="#dc3545")
        self.message_label.pack(fill="x", padx=14)

        self.grid_frame = ttk.Frame(self)
        self.grid_frame.pack(fill="both", expand=True, padx=12, pady=8)
        self.build_buttons()

    # ---- layout ----------------------------------------------------
    def make_button(self, row, col, text, span=1, label=None):
        btn = ttk.Button(self.grid_frame, text=label or text, style=style_for(text),
                         command=lambda t=text: self.press(t), takefocus=False)
        btn.grid(row=row, column=col, columnspan=span, sticky="nsew", padx=2, pady=2)
        return btn

    def build_buttons(self):
        g = self.grid_frame
        for c in range(8):
            g.columnconfigure(c, weight=1, uniform="col")
        row = 0
        for c, t in enumerate(TOP_ROW):
            self.make_button(row, c, t, label=t.rstrip("("))
        row += 1
        self.deg_button = None
        for c, t in enumerate(EXTRA_ROW):
            b = self.make_button(row, c, t)
            if t == "Deg":
                self.deg_button = b
        self.answer_button = self.make_button(row, 5, "Ans", span=3)
        row += 1
        for c, t in enumerate(CONST_ROW):
            self.make_button(row, c, t)
        row += 1
        for line in BUTTONS:
            for c, t in enumerate(line):
                self.make_button(row, c, t)
            row += 1
        for r in range(row):
            g.rowconfigure(r, weight=1)

    def apply_colors(self, colors):
        self.entry.configure(bg=colors["display_bg"], fg=colors["display_fg"],
                             insertbackground=colors["display_fg"])
        self.configure(style="TFrame")

    # ---- keyboard --------------------------------------------------
    def limit_length(self, proposed):
        if len(proposed) > 60:
            return False
        if proposed and not all(c in rules.ALLOWED_CHARS or c in "sincotaglqrxepmd ()" for c in proposed.lower()):
            return False
        if not rules.is_valid_start(proposed):
            return False
        self.entry.after_idle(lambda: self.entry.configure(validate="key"))
        return True

    def on_key(self, event):
        if event.keysym in ("BackSpace", "Delete", "Left", "Right", "Home", "End",
                            "Tab", "Return", "KP_Enter", "Escape"):
            if event.keysym == "BackSpace":
                self.press("\u232b")
                return "break"
            return None
        if event.state & 0x4:  # Ctrl+C / Ctrl+V / Ctrl+A
            return None
        ch = event.char
        if not ch:
            return None
        if ch in "0123456789":
            self.press(ch)
        elif ch == ".":
            self.press(".")
        elif ch in "+-*/^":
            self.press(ch)
        elif ch in "()%!":
            self.press("n!" if ch == "!" else ch)
        elif ch == "=":
            self.press("=")
        # every other key (letters etc.) is ignored
        return "break"

    def on_paste(self, _event):
        try:
            text = self.clipboard_get()
        except tk.TclError:
            return "break"
        clean = rules.filter_typed(text)
        if clean and rules.is_valid_start(clean):
            self.var.set((self.var.get() + clean)[:60])
        return "break"

    # ---- actions ---------------------------------------------------
    def set_text(self, text):
        self.var.set(text)
        self.entry.icursor("end")

    def press(self, key):
        text = self.var.get()
        self.message.set("")
        if self.just_evaluated and key not in ("=", "AC", "C", "\u232b", "Deg", "Rad"):
            if key in "+-*/^%" or key in ("mod", "n!", "x\u00b2", "x\u00b3"):
                pass  # keep answer and continue with it
            else:
                text = ""
        if key not in ("=",):
            self.just_evaluated = False

        if key in ("AC", "C"):
            self.set_text("")
            self.just_evaluated = False
            return
        if key == "\u232b":
            self.set_text(rules.delete_last(text))
        elif key in ("Deg", "Rad"):
            self.toggle_angle()
        elif key == "=":
            self.calculate()
        elif key == "Ans":
            if self.last_answer:
                self.set_text(text + self.last_answer)
        elif key == "+/-":
            self.set_text(rules.toggle_sign(text))
        elif key == ".":
            self.set_text(rules.add_dot(text))
        elif key in ("+", "-", "*", "/", "^"):
            self.set_text(rules.add_operator(text, key))
        elif key == "%":
            self.set_text(rules.add_percent(text))
        elif key == "mod":
            self.set_text(rules.add_mod(text))
        elif key == ")":
            self.set_text(rules.add_close_paren(text))
        elif key in INSERT_TEXT:
            insert = INSERT_TEXT[key]
            if key in ("x\u00b2", "x\u00b3", "n!") and not rules.ends_with_value(text):
                return
            self.set_text(text + insert)
        elif key in ("pi", "e", "(") or key.endswith("(") or key.isdigit():
            if rules.ends_with_value(text) and key.isdigit() and text[-1] in ")%!ei":
                key = "*" + key
            self.set_text(text + key)

    def toggle_angle(self):
        if self.calc.get_angle_mode() == "degrees":
            self.calc.set_angle_mode("radians")
            self.deg_button.configure(text="Rad")
        else:
            self.calc.set_angle_mode("degrees")
            self.deg_button.configure(text="Deg")

    def calculate(self):
        expression = self.var.get()
        if not expression:
            return
        try:
            result = evaluate(expression, self.calc)
        except CalculatorError as error:
            self.message.set(f"Error: {error}")
            return
        except (OverflowError, ValueError, ZeroDivisionError):
            self.message.set("Error: invalid calculation")
            return
        self.last_answer = result
        self.set_text(result)
        self.just_evaluated = True
