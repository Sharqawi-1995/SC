"""Rules for what may be typed into the display. No Tkinter here."""

OPERATORS = "+-*/^"
BLOCKED_AT_START = {"+", "^", "%", "=", "*", "/", "!"}
ONE_BEFORE = {"/", "*"}
ALLOWED_CHARS = set("0123456789.+-*/^%()!")


def ends_with_value(text):
    return bool(text) and (text[-1].isdigit() or text[-1] in ")%!." or text[-1] in "exi")


def number_has_dot(text):
    """True if the number being typed at the end already has a dot."""
    i = len(text)
    while i > 0 and (text[i - 1].isdigit() or text[i - 1] == "."):
        i -= 1
    return "." in text[i:]


def starts_number(text):
    return not text or text[-1] in OPERATORS or text[-1] == "("


def add_dot(text):
    if number_has_dot(text):
        return text
    return text + ("0." if starts_number(text) else ".")


def add_operator(text, op):
    """Append an operator; replaces a trailing operator, blocks bad starts."""
    if not text:
        return "-" if op == "-" else text
    if text[-1] in OPERATORS:
        if len(text) == 1 and text == "-":
            return text
        if text[-1] in ONE_BEFORE and op == "-" and text[-1] != "-":
            return text + op  # allow 5*-3
        return text[:-1] + op
    if text[-1] == "(":
        return text + op if op == "-" else text
    return text + op


def add_mod(text):
    if not ends_with_value(text):
        return text
    return text + " mod "


def add_percent(text):
    return text + "%" if ends_with_value(text) else text


def add_close_paren(text):
    if text.count("(") > text.count(")") and ends_with_value(text):
        return text + ")"
    return text


def toggle_sign(text):
    """Flip the sign of the whole expression."""
    if not text:
        return "-"
    if text.startswith("-(") and text.endswith(")"):
        return text[2:-1]
    if text.startswith("-") and not any(c in text[1:] for c in "+-*/^( "):
        return text[1:]
    if not any(c in text for c in "+-*/^()% !"):
        return "-" + text  # a plain number like 5 -> -5
    return "-(" + text + ")"


def delete_last(text):
    if text.endswith(" mod "):
        return text[:-5]
    for name in ("sin(", "cos(", "tan(", "log(", "ln(", "sqrt("):
        if text.endswith(name):
            return text[: -len(name)]
    return text[:-1]


def filter_typed(text):
    """Keep only allowed characters (letters, symbols blocked)."""
    return "".join(c for c in text if c in ALLOWED_CHARS)


def is_valid_start(text):
    return not text or text[0] not in BLOCKED_AT_START
