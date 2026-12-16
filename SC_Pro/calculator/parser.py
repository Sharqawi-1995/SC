from calculator.errors import CalculatorError

OPERATOR_CHARS = "+-*/^%()!"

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
        else:
            raise CalculatorError(f"Unexpected character: {ch}")
    return tokens
