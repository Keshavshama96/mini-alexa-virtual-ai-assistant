"""ai_concepts.py - Conceptual AI / ML / DL demonstrations (FR-13, FR-14).

No real model is trained here. Everything uses plain Python
conditionals and arithmetic.
"""

from datetime import datetime


# ---------------------------------------------------------------
# 1. RULE-BASED DECISION (FR-13)
# ---------------------------------------------------------------
def recommend_activity(hour=None):
    """Recommend an activity based on the hour of the day (0-23).

    AI/ML concepts shown:
      - Rule-based system: explicit if/elif rules written by a human.
      - Classification: the hour (input feature) is assigned to one
        label (breakfast, work, lunch ...), like a classifier would.
      - Decision-tree logic: each elif is a branch of a tiny tree.
    """
    if hour is None:
        hour = datetime.now().hour

    if 5 <= hour < 9:
        label = "Breakfast time! Have something healthy and plan your day."
    elif 9 <= hour < 12:
        label = "Peak focus time - great for studying or coding."
    elif 12 <= hour < 14:
        label = "Lunch time! Take a proper break."
    elif 14 <= hour < 17:
        label = "Good time for a project or a short walk."
    elif 17 <= hour < 20:
        label = "Evening - try some exercise or a hobby."
    elif 20 <= hour < 23:
        label = "Dinner and relaxing time. Maybe read a book."
    else:
        label = "It's late - time to rest and sleep well."

    return f"(Hour: {hour}:00) {label}"


# ---------------------------------------------------------------
# 2. PERCEPTRON / ARTIFICIAL NEURON (FR-14)
# ---------------------------------------------------------------
# Fixed weights and bias (NOT learned - set by hand for the demo).
WEIGHTS = [0.5, 0.3, 0.2]
BIAS = -1.0


def step_activation(value):
    """Activation function: output 1 if value > 0, otherwise 0."""
    if value > 0:
        return 1
    return 0


def neuron(inputs, weights, bias):
    """One artificial neuron.

    Forward propagation: inputs -> weights -> + bias -> activation.
    Returns (weighted_sum_plus_bias, output).
    """
    total = 0.0
    for x, w in zip(inputs, weights):
        total += x * w          # input multiplied by its weight
    total += bias               # add the bias
    return total, step_activation(total)


def perceptron_demo():
    """Ask for 3 numbers and run them through a perceptron.

    Also shows a tiny 'hidden layer': the first neuron's output is
    fed as the input of a second neuron.
    """
    print("Assistant: Perceptron demo - the simplest neural network unit.")
    print(f"           Weights = {WEIGHTS}, Bias = {BIAS} (fixed, not trained)")

    inputs = []
    for i in range(len(WEIGHTS)):
        text = input(f"Enter input {i + 1}: ").strip()
        try:
            inputs.append(float(text))
        except ValueError:
            return "That wasn't a number, so I stopped the demo. Try again with 'perceptron'."

    total, output = neuron(inputs, WEIGHTS, BIAS)
    lines = [
        f"Weighted sum + bias = {round(total, 3)}",
        f"Activation (step: >0 gives 1, else 0) -> Output = {output}",
    ]

    # Optional hidden layer: neuron 2 takes neuron 1's output as input.
    _, final_output = neuron([output], [1.0], -0.5)
    lines.append(f"Hidden layer neuron (takes {output} as input) -> Final output = {final_output}")
    return "\n".join(lines)
