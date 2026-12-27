"""Normalize schema.org uploadDate values to full ISO 8601 datetimes with a timezone."""
import re

def iso_upload_date(value: str) -> str:
    """Return a full ISO 8601 datetime with timezone.

    A bare YYYY-MM-DD date becomes YYYY-MM-DDT09:00:00-05:00.
    A value that already includes a time and timezone is preserved.
    """
    value = value.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return value + "T09:00:00-05:00"
    if re.search(r"T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})$", value):
        return value
    raise ValueError(f"uploadDate is not a date or a zoned datetime: {value}")
