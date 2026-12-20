# Scientific Calculator with Function Plotting

A desktop calculator written in Python 3 with Tkinter, `math`, NumPy and Matplotlib.

## Features
- **Basic:** + − × ÷, percentage, modulus (`mod`), decimals, clear (C), reset (AC), delete (⌫), +/-, Ans.
- **Scientific:** x², x³, √, power (`^`), 1/x, sin / cos / tan, log, ln, n!, π, e, Degree / Radian mode.
- **Plotting:** type a function of `x` (for example `sin(x)` or `x^2-3x`), plot several at once,
  zoom and pan with the Matplotlib toolbar, reset the view, clear all, remove single functions.
  Invalid functions show a clear error message.
- **UI:** organised, colour-coded buttons, light/dark theme (☾/☀), keyboard input
  (digits and operators; letters are blocked), Enter = calculate, Esc = reset.
- **Safe:** no `eval()`. Expressions are read by a hand-written parser; errors raise `CalculatorError`.

## Install
Python 3.9+ is required (Tkinter is included with the Windows/macOS installers from python.org).

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
python -m pip install -r requirements.txt
```
Linux only: if Tkinter is missing, run `sudo apt install python3-tk`.

## Run
Run from the folder that contains `calculator/`:
```bash
python app.py
```

## Tests
```bash
python -m unittest discover -s tests -t .
```

## Project structure
```
app.py                    starts the program
calculator/               logic only, never imports Tkinter
  errors.py               CalculatorError
  engine.py               Calculator (numbers, math module)
  array_engine.py         ArrayCalculator (NumPy arrays, invalid points -> nan)
  parser.py               tokenizer + recursive-descent parser, format_number, evaluate
  input_rules.py          what may be typed into the display
  plotting.py             FunctionPlotter (x values -> y values, validation, asymptotes)
ui/                       Tkinter screens
  main_window.py          window, tabs, themes
  calculator_frame.py     Calculator tab
  plot_frame.py           Plot tab
tests/                    unit tests for every logic module
screenshots/              put your screenshots here
```

## Architecture
Three layers: **engine** (math) -> **parser/plotter** (text to numbers) -> **UI**.
The same `Parser` works with `Calculator` (single numbers) or `ArrayCalculator` (whole NumPy
arrays for plotting) because both have the same method names.

## Screenshots
Add your own images to `screenshots/` and link them here:
`![Calculator](screenshots/calculator.png)` `![Plot](screenshots/plot.png)`
