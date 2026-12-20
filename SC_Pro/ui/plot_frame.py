"""Plot tab: Matplotlib figure with several functions, zoom and pan."""

import tkinter as tk
from tkinter import ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

from calculator.errors import CalculatorError
from calculator.plotting import FunctionPlotter

COLORS = ["#1f77b4", "#d62728", "#2ca02c", "#ff7f0e", "#9467bd", "#8c564b", "#e377c2", "#17becf"]
DEFAULT_VIEW = (-10, 10, -10, 10)
MAX_FUNCTIONS = len(COLORS)
REDRAW_DELAY_MS = 80


class PlotFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.plotter = FunctionPlotter("radians")
        self.functions = []  # list of (text, color)
        self.pending = None
        self.message = tk.StringVar()

        bar = ttk.Frame(self)
        bar.pack(fill="x", padx=8, pady=6)
        ttk.Label(bar, text="y =").pack(side="left")
        self.entry = ttk.Entry(bar, font=("Consolas", 12))
        self.entry.pack(side="left", fill="x", expand=True, padx=6)
        self.entry.bind("<Return>", lambda _e: self.add_function())
        ttk.Button(bar, text="Plot", style="Success.TButton", command=self.add_function).pack(side="left", padx=2)
        ttk.Button(bar, text="Clear", style="Danger.TButton", command=self.clear).pack(side="left", padx=2)
        ttk.Button(bar, text="Reset view", style="Secondary.TButton", command=self.reset_view).pack(side="left", padx=2)
        self.angle_button = ttk.Button(bar, text="Rad", style="Info.TButton", command=self.toggle_angle_mode)
        self.angle_button.pack(side="left", padx=2)

        ttk.Label(self, textvariable=self.message, foreground="#dc3545").pack(fill="x", padx=10)
        self.chips = ttk.Frame(self)
        self.chips.pack(fill="x", padx=8)

        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.axes = self.figure.add_subplot(111)
        self.axes.set_autoscale_on(False)  # we control the view ourselves
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.toolbar = NavigationToolbar2Tk(self.canvas, self, pack_toolbar=False)
        self.toolbar.pack(side="bottom", fill="x")
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        self.axes.callbacks.connect("xlim_changed", lambda _a: self.schedule_redraw())
        self.reset_view()

    def apply_colors(self, colors):
        pass  # the plot stays white in both themes

    # ---- functions -------------------------------------------------
    def add_function(self):
        text = self.entry.get().strip()
        self.message.set("")
        if not text:
            return
        if any(t == text for t, _c in self.functions):
            self.message.set("That function is already plotted")
            return
        if len(self.functions) >= MAX_FUNCTIONS:
            self.message.set(f"Maximum {MAX_FUNCTIONS} functions")
            return
        try:
            self.plotter.validate(text)
        except CalculatorError as error:
            self.message.set(f"Invalid function: {error}")
            return
        used = {c for _t, c in self.functions}
        color = next(c for c in COLORS if c not in used)
        self.functions.append((text, color))
        self.entry.delete(0, "end")
        self.refresh_chips()
        self.redraw()

    def remove_function(self, text):
        self.functions = [f for f in self.functions if f[0] != text]
        self.refresh_chips()
        self.redraw()

    def refresh_chips(self):
        for w in self.chips.winfo_children():
            w.destroy()
        for text, color in self.functions:
            chip = tk.Frame(self.chips, bg=color)
            chip.pack(side="left", padx=2, pady=2)
            tk.Label(chip, text=text, bg=color, fg="white").pack(side="left", padx=4)
            tk.Button(chip, text="\u2715", bg=color, fg="white", bd=0,
                      command=lambda t=text: self.remove_function(t)).pack(side="left")

    def clear(self):
        self.functions = []
        self.message.set("")
        self.refresh_chips()
        self.redraw()

    def reset_view(self):
        x0, x1, y0, y1 = DEFAULT_VIEW
        self.axes.set_xlim(x0, x1)
        self.axes.set_ylim(y0, y1)
        self.redraw()

    def toggle_angle_mode(self):
        new = "degrees" if self.plotter.calc.get_angle_mode() == "radians" else "radians"
        self.plotter.set_angle_mode(new)
        self.angle_button.configure(text="Deg" if new == "degrees" else "Rad")
        self.redraw()

    # ---- drawing ---------------------------------------------------
    def schedule_redraw(self):
        if self.pending is not None:
            self.after_cancel(self.pending)
        self.pending = self.after(REDRAW_DELAY_MS, self.redraw)

    def redraw(self):
        self.pending = None
        x0, x1 = self.axes.get_xlim()
        # remove old lines only (keep the view)
        for line in list(self.axes.lines):
            line.remove()
        self.axes.axhline(0, color="black", linewidth=1)
        self.axes.axvline(0, color="black", linewidth=1)
        for text, color in self.functions:
            try:
                x, y = self.plotter.compute(text, x0, x1)
            except CalculatorError as error:
                self.message.set(f"Error in '{text}': {error}")
                continue
            self.axes.plot(x, y, color=color, label=text)
        self.axes.grid(True, alpha=0.4)
        self.axes.set_xlabel("x")
        self.axes.set_ylabel("y")
        if self.functions:
            self.axes.legend(loc="upper right")
        elif self.axes.get_legend():
            self.axes.get_legend().remove()
        self.canvas.draw_idle()
