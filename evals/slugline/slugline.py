import re
import unicodedata


def slugify(title: str) -> str:
    """Return a lowercase ASCII slug. Raises ValueError if nothing usable is left."""
    plain = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")
    if not slug:
        raise ValueError("The title has no letters or numbers that fit in a slug")
    return slug
