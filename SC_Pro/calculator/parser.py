from calculator.engine import e, pi
from calculator.errors import CalculatorError

OPERATOR_CHARS = "+-*/^%()!"
FUNCTIONS = {
    "sin": "sin",
    "cos": "cos",
    "tan": "tan",
    "log": "log10",
    "ln": "ln",
    "sqrt": "sqrt",
}
CONSTANTS = {"pi": pi, "e": e}
KNOWN_WORDS = sorted(
    list(FUNCTIONS) + list(CONSTANTS) + ["mod", "x"], key=len, reverse=True
)


def split_word(word):
    parts = []
    while word:
        for name in KNOWN_WORDS:
            if word.startswith(name):
                parts.append(name)
                word = word[len(name) :]
                break
        else:
            return None
    return parts

def word_token(name):
    if name in FUNCTIONS:
        return ("func", name)
    if name in CONSTANTS:
        return ("const", name)
    if name == "mod":
        return ("op", "mod")
    return ("var", "x")

def tokenize(text):
    tokens = []
    pos = 0
    while pos < len(text):
        ch = text[pos]
        if ch.isspace():
            pos += 1
        elif ch.isdigit() or ch == ".":
            start = pos
            while pos < len(text) and (text[pos].isdigit() or text[pos] == "."):
                pos += 1
            try:
                tokens.append(("num", float(text[start:pos])))
            except ValueError:
                raise CalculatorError("Invalid number")
        elif ch in OPERATOR_CHARS:
            tokens.append(("op", ch))
            pos += 1
        elif ch.isalpha():
            start = pos
            while pos < len(text) and text[pos].isalpha():
                pos += 1
            word = text[start:pos].lower()
            parts = split_word(word)
            if parts is None:
                raise CalculatorError(f"Unknown word: {word}")
            for part in parts:
                tokens.append(word_token(part))
        else:
            raise CalculatorError(f"Unexpected character: {ch}")
    return tokens
