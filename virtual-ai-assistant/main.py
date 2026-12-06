"""main.py - Entry point for Mini Alexa (Virtual AI Assistant).

Main loop:  input -> normalize -> keyword match -> respond -> repeat

AI concepts shown here:
  - Rule-based system: every response comes from an explicit rule.
  - Command / intent recognition: keywords decide the 'intent'.
  - Pattern matching: .lower(), .split() and 'in' detect keywords.
  - ML analogy: the 'session' dictionary remembers things (name,
    command counts) during the run, like a model keeping parameters.
"""

import greetings
import datetime_utils
import calculator
import content
import game
import ai_concepts
import help_menu

# Words that end the session
EXIT_WORDS = {"exit", "quit", "bye", "goodbye"}
# Words that count as a greeting
GREETING_WORDS = {"hi", "hello", "hey", "hii", "namaste"}

# Session memory (in-memory only, resets on restart)
session = {"name": "Friend", "commands_used": 0}


def normalize(text):
    """Lowercase and strip spaces so matching is consistent."""
    return text.lower().strip()


def has_arithmetic(text):
    """True if the text contains something like '12 + 8'."""
    return calculator.parse_expression(text) is not None


def respond_calculator(text):
    """Handle the calculate command; ask for an expression if missing."""
    if not has_arithmetic(text):
        text = input("What should I calculate? (e.g. 12 + 8): ")
    return calculator.calculate(text)


def respond_fallback():
    """Friendly reply for unrecognized input (FR-12)."""
    return "I'm not sure I understood that - type 'help' to see what I can do."


def route(text):
    """Match the user's text to a feature and return the response.

    Returns None when the user wants to exit.
    """
    words = set(text.split())  # whole-word matching avoids false matches

    if words & EXIT_WORDS:
        return None
    if "help" in words or "commands" in words:
        return help_menu.get_help_text()
    if "calculate" in words or "calc" in words or has_arithmetic(text):
        return respond_calculator(text)
    if "recommend" in words or "suggest" in words or "activity" in words:
        return ai_concepts.recommend_activity()
    if "perceptron" in words or "neuron" in words:
        return ai_concepts.perceptron_demo()
    if "game" in words or "guess" in words or "play" in words:
        game.play_guessing_game()
        return "Thanks for playing, " + session["name"] + "!"
    if "joke" in words:
        return content.get_random_joke()
    if "quote" in words or "motivate" in words or "motivation" in words:
        return content.get_random_quote()
    if "fact" in words:
        return content.get_random_fact()
    if "time" in words:
        return datetime_utils.get_current_time()
    if "date" in words or "today" in words:
        return datetime_utils.get_current_date()
    if words & GREETING_WORDS:
        return greetings.respond_greeting(session["name"])
    return respond_fallback()


def end_session():
    """Print the goodbye message (FR-11)."""
    print(f"Assistant: Goodbye, {session['name']}! Have a great day.")


def run_assistant():
    """Run the greeting and then the main input loop."""
    print("=" * 43)
    print("        MINI ALEXA - VIRTUAL ASSISTANT")
    print("=" * 43)
    print(f"Assistant: Hi! I'm {greetings.ASSISTANT_NAME}. What's your name?")
    session["name"] = greetings.get_user_name()
    print("Assistant:", greetings.build_greeting(session["name"]))

    while True:
        user_text = normalize(input("\nYou: "))
        if user_text == "":
            continue  # ignore empty input

        response = route(user_text)
        if response is None:  # exit command
            break

        session["commands_used"] += 1
        print("Assistant:", response)

    end_session()
    print("=" * 43)


def main():
    """Top-level wrapper that handles unexpected errors."""
    try:
        run_assistant()
    except (KeyboardInterrupt, EOFError):
        print(f"\nAssistant: Goodbye, {session['name']}! Have a great day.")
    except Exception as error:  # last-resort safety net
        print(f"\nAssistant: Something went wrong ({error}). Closing safely.")


if __name__ == "__main__":
    main()
