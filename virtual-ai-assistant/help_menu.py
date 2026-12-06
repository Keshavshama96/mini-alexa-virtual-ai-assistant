"""help_menu.py - Help text (FR-10)."""

COMMANDS = [
    ("hello / hi", "greet the assistant"),
    ("time", "show current time"),
    ("date", "show current date"),
    ("calculate", "do a calculation, e.g. calculate 12 + 8"),
    ("joke", "tell a joke"),
    ("quote", "motivational quote"),
    ("fact", "random fact"),
    ("game", "play number guessing game"),
    ("recommend", "activity suggestion based on time of day"),
    ("perceptron", "see a simple neuron (AI demo)"),
    ("help", "show this menu"),
    ("exit / quit / bye", "quit the assistant"),
]


def get_help_text():
    """Build the formatted help menu as one string."""
    lines = ["Here is what I can do:"]
    for command, description in COMMANDS:
        lines.append(f"  - {command:<18} {description}")
    return "\n".join(lines)


def print_help():
    """Print the help menu."""
    print("Assistant:", get_help_text())
