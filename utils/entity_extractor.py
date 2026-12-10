
import re


def extract_entities(text, intent=None):

    text = text.strip()
    entities = {}

    # --------------------------------------------------
    # TIME EXTRACTION
    # Examples: 6 AM, 7:30 PM, 18:45
    # --------------------------------------------------

    time_pattern = (
        r"\b(?:"
        r"(?:0?[1-9]|1[0-2])(?::[0-5]\d)?\s*(?:a\.?m\.?|p\.?m\.?)"
        r"|(?:[01]?\d|2[0-3]):[0-5]\d"
        r")\b"
    )

    time_match = re.search(time_pattern, text, re.IGNORECASE)

    if time_match:
        entities["time"] = time_match.group().strip()

    # --------------------------------------------------
    # DATE EXTRACTION
    # --------------------------------------------------

    date_pattern = (
        r"\b(?:today|tomorrow|tonight|"
        r"monday|tuesday|wednesday|thursday|friday|"
        r"saturday|sunday|weekend|next week)\b"
    )

    date_match = re.search(date_pattern, text, re.IGNORECASE)

    if date_match:
        entities["date"] = date_match.group().lower()

    # --------------------------------------------------
    # LOCATION EXTRACTION
    # --------------------------------------------------

    cities = [
        "Chennai",
        "Bangalore",
        "Bengaluru",
        "Mumbai",
        "Delhi",
        "Hyderabad",
        "Kolkata",
        "Pune",
        "London",
        "New York",
        "Tokyo"
    ]

    for city in cities:
        if re.search(
            r"\b" + re.escape(city) + r"\b",
            text,
            re.IGNORECASE
        ):
            entities["location"] = city
            break

    # --------------------------------------------------
    # APPLICATION EXTRACTION
    # --------------------------------------------------

    if intent == "open_application":

        app_match = re.search(
            r"\b(?:open|launch|start|close|exit|run)\s+(.+)",
            text,
            re.IGNORECASE
        )

        if app_match:
            entities["application"] = (
                app_match.group(1).strip(" .!?")
            )

    # --------------------------------------------------
    # MUSIC REQUEST EXTRACTION
    # --------------------------------------------------

    if intent == "play_music":

        music_match = re.search(
            r"\bplay\s+(.+)",
            text,
            re.IGNORECASE
        )

        if music_match:
            entities["music_request"] = (
                music_match.group(1).strip(" .!?")
            )

    # --------------------------------------------------
    # REMINDER EXTRACTION
    # --------------------------------------------------

    if intent == "create_reminder":

        reminder_match = re.search(
            r"\b(?:remind me to|reminder to|remember to)\s+(.+)",
            text,
            re.IGNORECASE
        )

        if reminder_match:

            reminder_text = reminder_match.group(1).strip(" .!?")

            # Remove extracted date
            reminder_text = re.sub(
                date_pattern,
                "",
                reminder_text,
                flags=re.IGNORECASE
            )

            # Remove extracted time
            reminder_text = re.sub(
                time_pattern,
                "",
                reminder_text,
                flags=re.IGNORECASE
            )

            # Remove leftover connecting words
            reminder_text = re.sub(
                r"\b(?:at|by|on)\b",
                "",
                reminder_text,
                flags=re.IGNORECASE
            )

            # Clean extra spaces and punctuation
            reminder_text = re.sub(
                r"\s+",
                " ",
                reminder_text
            ).strip(" ,.!?")

            if reminder_text:
                entities["reminder"] = reminder_text

    # --------------------------------------------------
    # WEB SEARCH EXTRACTION
    # --------------------------------------------------

    if intent == "search_web":

        search_match = re.search(
            r"\b(?:search for|look up|find|search)\s+(.+)",
            text,
            re.IGNORECASE
        )

        if search_match:
            entities["search_query"] = (
                search_match.group(1).strip(" .!?")
            )

    return entities
