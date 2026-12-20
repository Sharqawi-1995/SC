"""Main window: tabs, themes and button styles."""

import tkinter as tk
from tkinter import ttk

from ui.calculator_frame import CalculatorFrame
from ui.plot_frame import PlotFrame

LIGHT = {
    "bg": "#f1f3f5", "display_bg": "#ffffff", "display_fg": "#212529",
    "Primary": "#0d6efd", "Secondary": "#6c757d", "Success": "#198754",
    "Info": "#0dcaf0", "Warning": "#ffc107", "Danger": "#dc3545",
    "text": "#212529", "btn_fg": "#ffffff",
}
DARK = {
    "bg": "#212529", "display_bg": "#343a40", "display_fg": "#f8f9fa",
    "Primary": "#375a7f", "Secondary": "#495057", "Success": "#00bc8c",
    "Info": "#3498db", "Warning": "#f39c12", "Danger": "#e74c3c",
    "text": "#f8f9fa", "btn_fg": "#ffffff",
}
BUTTON_KINDS = ["Primary", "Secondary", "Success", "Info", "Warning", "Danger"]


def darker(color, factor=0.85):
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return "#{:02x}{:02x}{:02x}".format(int(r * factor), int(g * factor), int(b * factor))


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Scientific Calculator")
        self.geometry("760x640")
        self.minsize(520, 560)
        self.dark = False
        self.style = ttk.Style(self)
        self.style.theme_use("clam")

        top = tk.Frame(self)
        top.pack(fill="x")
        self.top = top
        self.theme_button = ttk.Button(top, text="\u263e", width=3, command=self.toggle_theme)
        self.theme_button.pack(side="right", padx=8, pady=4)

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True)
        self.calculator_frame = CalculatorFrame(self.notebook)
        self.plot_frame = PlotFrame(self.notebook)
        self.notebook.add(self.calculator_frame, text="Calculator")
        self.notebook.add(self.plot_frame, text="Plot")
        self.apply_theme()

    def toggle_theme(self):
        self.dark = not self.dark
        self.apply_theme()

    def apply_theme(self):
        colors = DARK if self.dark else LIGHT
        self.configure(bg=colors["bg"])
        self.top.configure(bg=colors["bg"])
        self.theme_button.configure(text="\u2600" if self.dark else "\u263e")
        self.style.configure("TNotebook", background=colors["bg"])
        self.style.configure("TNotebook.Tab", padding=(14, 6))
        self.style.configure("TFrame", background=colors["bg"])
        self.style.configure("TLabel", background=colors["bg"], foreground=colors["text"])
        for kind in BUTTON_KINDS:
            base = colors[kind]
            fg = "#212529" if kind in ("Warning", "Info") and not self.dark else colors["btn_fg"]
            self.style.configure(f"{kind}.TButton", background=base, foreground=fg,
                                 font=("Segoe UI", 11), padding=6, borderwidth=0)
            self.style.map(f"{kind}.TButton", background=[("active", darker(base))])
        self.calculator_frame.apply_colors(colors)
        self.plot_frame.apply_colors(colors)
