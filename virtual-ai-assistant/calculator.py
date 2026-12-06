"""calculator.py - Basic arithmetic (FR-05).

Handles invalid input and division by zero without crashing.
"""

import re

# Matches: number  operator  number   (e.g. 12 + 8, 5.5*2, -3 / 4)
EXPRESSION_PATTERN = re.compile(
    r"(-?\d+(?:\.\d+)?)\s*([+\-*/x])\s*(-?\d+(?:\.\d+)?)"
)


def parse_expression(text):
    """Find 'number operator number' inside text.

    Returns (num1, operator, num2) or None if nothing valid is found.
    """
    match = EXPRESSION_PATTERN.search(text)
    if match is None:
        return None
    num1 = float(match.group(1))
    operator = match.group(2)
    num2 = float(match.group(3))
    if operator == "x":  # allow 'x' as a multiplication sign
        operator = "*"
    return num1, operator, num2


def format_number(value):
    """Show 20.0 as 20, but keep 2.5 as 2.5."""
    if value == int(value):
        return str(int(value))
    return str(round(value, 4))


def calculate(text):
    """Parse the text, perform the operation and return a message."""
    parsed = parse_expression(text)
    if parsed is None:
        return ("I couldn't find a calculation. "
                "Try something like: calculate 12 + 8")

    num1, operator, num2 = parsed
    try:
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        else:  # operator == "/"
            result = num1 / num2
    except ZeroDivisionError:
        return "I can't divide by zero - try a different number."

    return f"The result is {format_number(result)}"
