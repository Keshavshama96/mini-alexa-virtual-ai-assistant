"""greetings.py - Greeting logic and name capture (FR-01, FR-02).

AI concept: Human-Computer Interaction. The assistant starts the
conversation and stores the user's name for the whole session.
"""

ASSISTANT_NAME = "Mini Alexa"


def get_user_name():
    """Ask the user for their name and return it.

    If the user just presses Enter, a friendly default name is used.
    """
    name = input("You: ").strip()
    if name == "":
        name = "Friend"
    return name.title()


def build_greeting(user_name):
    """Return the welcome message shown after the name is captured."""
    return (f"Nice to meet you, {user_name}! "
            "Type 'help' to see what I can do.")


def respond_greeting(user_name):
    """Reply when the user says hi/hello/hey."""
    return f"Hello, {user_name}! How can I help you today?"
