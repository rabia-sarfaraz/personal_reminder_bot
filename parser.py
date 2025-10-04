from datetime import datetime, timedelta
import re
import dateparser

def parse_reminder(text: str):
    """
    Detects and returns datetime object from reminder text.
    If not found, returns current time + 1 minute (default).
    """

    # Step 1: Try to detect using `dateparser` (handles natural language)
    parsed_time = dateparser.parse(text, settings={'PREFER_DATES_FROM': 'future'})

    if parsed_time:
        print(f"⏰ Parsed datetime: {parsed_time}")
        return parsed_time.isoformat()

    # Step 2: Fallback patterns (if user says "after 10 minutes" etc.)
    match = re.search(r'after (\d+) (minute|hour|day|minutes|hours|days)', text.lower())
    if match:
        amount = int(match.group(1))
        unit = match.group(2)
        now = datetime.now()
        if 'hour' in unit:
            parsed_time = now + timedelta(hours=amount)
        elif 'day' in unit:
            parsed_time = now + timedelta(days=amount)
        else:
            parsed_time = now + timedelta(minutes=amount)
        print(f"🕓 Parsed via fallback: {parsed_time}")
        return parsed_time.isoformat()

    # Step 3: Default (if no time found)
    default_time = datetime.now() + timedelta(minutes=1)
    print(f"⚙️ Default time used: {default_time}")
    return default_time.isoformat()
