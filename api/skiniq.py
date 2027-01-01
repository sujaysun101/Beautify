"""SkinIQ session and input validator for Beautify."""

from __future__ import annotations

ALLOWED_SKIN_TYPES = frozenset({"oily", "dry", "combination", "normal", "sensitive"})
ALLOWED_CONCERNS = frozenset({"acne", "hyperpigmentation", "redness", "fine_lines", "dryness", "texture"})


def validate_assessment(skin_type: str, concerns: list[str], age: int) -> list[str]:
    """Validate a SkinIQ intake payload before persistence or recommendation."""
    errors: list[str] = []
    if skin_type.strip().lower() not in ALLOWED_SKIN_TYPES:
        errors.append(f"invalid skin_type: {skin_type!r}")
    if not concerns:
        errors.append("at least one skin concern is required")
    else:
        for c in concerns:
            if c.strip().lower() not in ALLOWED_CONCERNS:
                errors.append(f"invalid concern: {c!r}")
    if not isinstance(age, int) or age < 13 or age > 120:
        errors.append("age must be an integer between 13 and 120")
    return errors
