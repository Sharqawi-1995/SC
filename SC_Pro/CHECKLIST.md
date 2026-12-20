# Requirements checklist

| ID | Requirement | Where | Done |
|----|-------------|-------|------|
| A1 | + − × ÷ | engine.py | [x] |
| A2 | Percentage | engine.percent, parser postfix % | [x] |
| A3 | Modulus | engine.modulus, `mod` | [x] |
| A4 | Decimals | input_rules.add_dot, parser | [x] |
| A5 | Clear / delete / reset / +/- | calculator_frame, input_rules | [x] |
| B1-B8 | square, sqrt, power, cube, reciprocal, trig, log, ln, factorial, pi, e, deg/rad | engine.py | [x] |
| C1-C8 | plot f(x), axes, many functions, grid/scales, zoom/pan, clear/reset, invalid input | plotting.py, plot_frame.py | [x] |
| D1-D6 | friendly UI, organised buttons, display, separate plot area, keyboard, error messages | ui/ | [x] |
| T1 | OOP | classes in every module | [x] |
| T2 | Validation and exceptions | CalculatorError | [x] |
| T3 | No unrestricted eval | parser.py (grep finds none) | [x] |
| T4 | Logic separate from UI | calculator/ has no Tkinter | [x] |
| T5 | Cross-platform | plain Tkinter, no OS code (only tested on Linux logic) | [ ] test on your PC |
| R1-R3 | README install/run | README.md | [x] |
| R4 | Screenshots | screenshots/ | [ ] take yours |
