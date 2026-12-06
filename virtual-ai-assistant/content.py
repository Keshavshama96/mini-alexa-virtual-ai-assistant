"""content.py - Quotes, jokes and facts (FR-06, FR-07, FR-08).

AI concept: Recommendation logic. Picking an item from a list is a
very simple version of how recommendation engines choose content.
"""

import random

QUOTES = [
    "The only way to do great work is to love what you do.",
    "Believe you can and you're halfway there.",
    "Small steps every day lead to big results.",
    "Don't watch the clock; do what it does. Keep going.",
    "Mistakes are proof that you are trying.",
    "Dream big, start small, act now.",
    "Your limitation is only your imagination.",
    "Push yourself, because no one else is going to do it for you.",
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I would tell you a UDP joke, but you might not get it.",
    "Why was the computer cold? It left its Windows open.",
    "There are 10 types of people: those who understand binary and those who don't.",
    "A SQL query walks into a bar, sees two tables and asks: 'Can I join you?'",
    "Why did the Python programmer wear glasses? Because they couldn't C.",
]

FACTS = [
    "The first computer bug was a real moth found in a Harvard computer in 1947.",
    "Python is named after Monty Python, not the snake.",
    "The term 'Artificial Intelligence' was coined in 1956.",
    "Honey never spoils - edible honey was found in ancient Egyptian tombs.",
    "A single perceptron was invented by Frank Rosenblatt in 1958.",
    "The first 1 GB hard drive (1980) weighed over 200 kilograms.",
    "Octopuses have three hearts.",
]


def get_random_quote():
    """Return one random motivational quote."""
    return random.choice(QUOTES)


def get_random_joke():
    """Return one random joke."""
    return random.choice(JOKES)


def get_random_fact():
    """Return one random fact."""
    return random.choice(FACTS)
