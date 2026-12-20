"""Safe expression parser (no eval).

Text -> tokens -> recursive-descent parser -> calls on a calculator object.
The calculator can be Calculator (numbers) or ArrayCalculator (NumPy arrays).

Precedence, lowest to highest:
    expression : + -
    term       : * / mod  (and implicit multiplication such as 2pi, 3(4))
    unary      : leading - or +
    power      : ^   (right-associative)
    postfix    : % !
    primary    : number, constant, x, function call, ( expression )
"""

from calculator.engine import Calculator
from calculator.errors import CalculatorError

OPERATOR_CHARS = "+-*/^%()!"

# word -> name of the calculator method
FUNCTIONS = {
    "sin": "sin",
    "cos": "cos",
    "tan": "tan",
    "log": "log10",
    "ln": "ln",
    "sqrt": "sqrt",
}
CONSTANTS = {"pi": "PI", "e": "E"}
KNOWN_WORDS = ["sin", "cos", "tan", "log", "ln", "sqrt", "pi", "mod", "e", "x"]


# ---------------------------------------------------------------- tokens
def split_word(word):
    """Split glued letters such as 'pimod' into ['pi', 'mod'] or raise."""
    parts = []
    i = 0
    while i < len(word):
        for known in sorted(KNOWN_WORDS, key=len, reverse=True):
            if word.startswith(known, i):
                parts.append(known)
                i += len(known)
                break
        else:
            raise CalculatorError(f"Unknown word: '{word}'")
    return parts


def word_token(word):
    if word in FUNCTIONS:
        return ("func", word)
    if word in CONSTANTS:
        return ("const", word)
    if word == "mod":
        return ("mod", "mod")
    return ("var", "x")  # only 'x' is left in KNOWN_WORDS


def tokenize(text):
    tokens = []
    i = 0
    text = text.lower()
    while i < len(text):
        ch = text[i]
        if ch.isspace():
            i += 1
        elif ch.isdigit() or ch == ".":
            start = i
            while i < len(text) and (text[i].isdigit() or text[i] == "."):
                i += 1
            piece = text[start:i]
            if piece.count(".") > 1 or piece == ".":
                raise CalculatorError(f"Invalid number: '{piece}'")
            tokens.append(("num", float(piece)))
        elif ch in OPERATOR_CHARS:
            tokens.append(("op", ch))
            i += 1
        elif ch.isalpha():
            start = i
            while i < len(text) and text[i].isalpha():
                i += 1
            for part in split_word(text[start:i]):
                tokens.append(word_token(part))
        else:
            raise CalculatorError(f"Unexpected character: '{ch}'")
    return tokens


# ---------------------------------------------------------------- parser
class Parser:
    def __init__(self, calc):
        self.calc = calc
        self.tokens = []
        self.pos = 0
        self.x = None

    # helpers
    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def next_token(self):
        token = self.peek()
        self.pos += 1
        return token

    def accept(self, kind, value=None):
        token = self.peek()
        if token and token[0] == kind and (value is None or token[1] == value):
            self.pos += 1
            return True
        return False

    def starts_value(self):
        token = self.peek()
        if token is None:
            return False
        kind, value = token
        return kind in ("num", "func", "const", "var") or (kind == "op" and value == "(")

    # entry point
    def parse(self, text, x=None):
        self.tokens = tokenize(text)
        self.pos = 0
        self.x = x
        if not self.tokens:
            raise CalculatorError("Empty expression")
        result = self.expression()
        if self.peek() is not None:
            raise CalculatorError(f"Unexpected '{self.peek()[1]}'")
        return result

    # grammar levels
    def expression(self):
        left = self.term()
        while True:
            if self.accept("op", "+"):
                left = self.calc.add(left, self.term())
            elif self.accept("op", "-"):
                left = self.calc.subtract(left, self.term())
            else:
                return left

    def term(self):
        left = self.unary()
        while True:
            if self.accept("op", "*"):
                left = self.calc.multiply(left, self.unary())
            elif self.accept("op", "/"):
                left = self.calc.divide(left, self.unary())
            elif self.accept("mod", "mod"):
                left = self.calc.modulus(left, self.unary())
            elif self.starts_value():  # implicit multiplication
                left = self.calc.multiply(left, self.unary())
            else:
                return left

    def unary(self):
        if self.accept("op", "-"):
            return self.calc.negate(self.unary())
        if self.accept("op", "+"):
            return self.unary()
        return self.power()

    def power(self):
        base = self.postfix()
        if self.accept("op", "^"):
            return self.calc.power(base, self.unary())
        return base

    def postfix(self):
        value = self.primary()
        while True:
            if self.accept("op", "%"):
                value = self.calc.percent(value)
            elif self.accept("op", "!"):
                value = self.calc.factorial(value)
            else:
                return value

    def primary(self):
        token = self.next_token()
        if token is None:
            raise CalculatorError("Incomplete expression")
        kind, value = token
        if kind == "num":
            return value
        if kind == "const":
            return getattr(self.calc, CONSTANTS[value])
        if kind == "var":
            if self.x is None:
                raise CalculatorError("'x' can only be used in the Plot tab")
            return self.x
        if kind == "func":
            # names come from the FUNCTIONS whitelist, so getattr is safe
            method = getattr(self.calc, FUNCTIONS[value])
            return method(self.power())
        if kind == "op" and value == "(":
            inner = self.expression()
            self.accept("op", ")")  # a missing ")" at the end is auto-closed
            return inner
        raise CalculatorError(f"Unexpected '{value}'")


# ---------------------------------------------------------------- output
def format_number(value):
    value = float(value)
    if value != value or value in (float("inf"), float("-inf")):
        raise CalculatorError("Result is too large")
    value = round(value, 10)
    if value == 0:
        return "0"
    if value == int(value) and abs(value) < 1e15:
        return str(int(value))
    if abs(value) >= 1e15 or abs(value) < 1e-10:
        return f"{value:.10g}"
    return f"{value:.10f}".rstrip("0").rstrip(".")


def evaluate_number(text, calc=None, x=None):
    """Return the raw result (a number, or an array when x is an array)."""
    calc = calc or Calculator()
    return Parser(calc).parse(text, x)


def evaluate(text, calc=None):
    """Return the result as a display string."""
    return format_number(evaluate_number(text, calc))
