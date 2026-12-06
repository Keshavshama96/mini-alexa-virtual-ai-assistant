# Mini Alexa - Virtual AI Assistant

A text-based, rule-based virtual assistant that runs offline in the terminal.
Built with the Python standard library only (no external packages).

Project Code: AI-INT-P1-VAA | Nexbridge Technologies AI Internship Program

## Setup

1. Install Python 3.x
2. Clone or download this repository
3. Open a terminal and go to the project folder:

```
cd virtual-ai-assistant
```

4. Run:

```
python main.py
```

## Commands

| Command | What it does |
| --- | --- |
| hello / hi | Greets you by name |
| time | Shows current time |
| date | Shows current date |
| calculate 12 + 8 | Basic arithmetic (+ - * /) |
| joke | Random joke |
| quote | Random motivational quote |
| fact | Random fact |
| game | Number guessing game (1-20, 5 tries) |
| recommend | Activity suggestion based on time of day (rule-based AI demo) |
| perceptron | Simple neuron demo (DL concept) |
| help | Shows all commands |
| exit / quit / bye | Ends the session |

## Project Structure

```
virtual-ai-assistant/
|-- main.py            entry point and main loop
|-- greetings.py       greeting and name capture
|-- datetime_utils.py  date and time
|-- calculator.py      arithmetic parsing and calculation
|-- content.py         quotes, jokes, facts
|-- game.py            number guessing game
|-- ai_concepts.py     rule-based recommendation + perceptron demo
|-- help_menu.py       help text
|-- README.md
```

## AI / ML / DL Concepts Demonstrated

- **Rule-based system**: the whole assistant is explicit if/elif rules (`main.route`).
- **Intent recognition / keyword detection**: keywords decide which feature runs.
- **Classification / decision tree**: `recommend_activity()` maps the hour to a label using branches.
- **Recommendation logic**: random choice from lists in `content.py`.
- **Session memory (ML analogy)**: the `session` dictionary remembers the user's name.
- **Artificial neuron / perceptron**: inputs x weights + bias -> step activation -> output (`perceptron_demo()`).
- **Forward propagation and hidden layer**: output of neuron 1 feeds neuron 2.

No real machine learning model is trained.

## Testing

Try invalid inputs such as `calculate 5 / 0`, `calculate abc`, random text,
and non-numeric guesses. The program should never crash.
