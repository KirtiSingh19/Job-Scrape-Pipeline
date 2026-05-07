from __future__ import annotations

import re
from datetime import datetime


def extract_salary_number(salary_text: str) -> int:
    """Extract the first salary number from text."""
    if not salary_text:
        return 0

    cleaned = salary_text.replace(",", "")
    match = re.search(r"(\d+)", cleaned)
    if not match:
        return 0

    return int(match.group(1))


def get_timestamp() -> str:
    """Return timestamp string for exported filenames."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")
