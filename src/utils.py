# TODO
import re
from datetime import datetime
from dateutil import parser


def normalize_text(text):
    """
    Normalize text by lowercasing, removing punctuation,
    and collapsing multiple spaces.
    """
    if text is None:
        return ""

    text = str(text).lower().strip()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)

    return text


def normalize_location(location):
    if location is None:
        return ""

    location = normalize_text(location)

    replacements = {
        "conference room": "conference",
        "teams": "microsoft teams",
        "virtual": "online",
        "zoom meeting": "zoom"
    }

    for k, v in replacements.items():
        location = location.replace(k, v)

    return location


def parse_datetime(date_str, time_str=None):
    """
    Converts date + time into datetime object.
    Handles malformed dates.
    """

    if date_str is None:
        return None

    try:
        if time_str:
            return parser.parse(f"{date_str} {time_str}")
        else:
            return parser.parse(date_str)

    except Exception:
        return None


def time_difference_minutes(dt1, dt2):

    if dt1 is None or dt2 is None:
        return None

    return abs((dt1 - dt2).total_seconds()) / 60


def safe_lower(value):

    if value is None:
        return ""

    return str(value).lower()


def normalize_email(email):

    if email is None:
        return ""

    email = email.lower().strip()

    email = email.replace("[at]", "@")

    return email