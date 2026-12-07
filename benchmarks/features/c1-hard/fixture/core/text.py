import re


def to_url_key(value: str) -> str:
    """URL-safe key: lowercase, runs of non-alphanumerics become one hyphen, no edge hyphens."""
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def initials(name: str) -> str:
    return "".join(p[0].upper() for p in name.split() if p)
