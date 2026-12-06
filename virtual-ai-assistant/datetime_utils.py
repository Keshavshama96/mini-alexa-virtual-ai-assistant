"""datetime_utils.py - Date and time reporting (FR-03, FR-04)."""

from datetime import datetime


def get_current_time():
    """Return the current time as a friendly string, e.g. 3:45 PM."""
    now = datetime.now()
    # %I = 12-hour clock, %M = minutes, %p = AM/PM
    return "It's currently " + now.strftime("%I:%M %p").lstrip("0") + "."


def get_current_date():
    """Return today's date as a friendly string."""
    now = datetime.now()
    return "Today is " + now.strftime("%A, %d %B %Y") + "."
