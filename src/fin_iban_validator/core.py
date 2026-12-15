"""ISO 13616 IBAN, ISO 9362 BIC, and Luhn card validation/formatting."""

from __future__ import annotations

import re

IBAN_LENGTHS = {
    "GB": 22,
    "DE": 22,
    "FR": 27,
    "ES": 24,
    "IT": 27,
    "NL": 18,
    "BE": 16,
    "CH": 21,
    "US": 0,
    "AU": 0,
    "PL": 28,
    "SE": 24,
}
BIC_RE = re.compile(r"^[A-Z]{4}[A-Z]{2}[A-Z0-9]{2}([A-Z0-9]{3})?$")


def _mod97(iban_rearranged):
    remainder = 0
    for ch in iban_rearranged:
        digits = str(ord(ch) - 55) if ch.isalpha() else ch
        for digit in digits:
            remainder = (remainder * 10 + int(digit)) % 97
    return remainder


def validate_iban(value):
    compact = re.sub(r"\s+", "", str(value or "")).upper()
    result = {
        "valid": False,
        "iban": compact,
        "country": compact[:2],
        "check_digits": compact[2:4],
        "bban": compact[4:],
        "reason": "",
    }
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{11,30}", compact):
        result["reason"] = "malformed IBAN"
        return result
    expected_len = IBAN_LENGTHS.get(compact[:2])
    if expected_len and len(compact) != expected_len:
        result["reason"] = f"length {len(compact)} != {expected_len} for {compact[:2]}"
        return result
    if _mod97(compact[4:] + compact[:4]) != 1:
        result["reason"] = "mod-97 checksum failed"
        return result
    result["valid"] = True
    return result


def format_iban(value):
    compact = re.sub(r"\s+", "", str(value or "")).upper()
    return " ".join(compact[i : i + 4] for i in range(0, len(compact), 4))


def validate_bic(value):
    compact = str(value or "").strip().upper()
    valid = bool(BIC_RE.match(compact))
    return {
        "valid": valid,
        "bic": compact,
        "bank": compact[:4] if valid else "",
        "country": compact[4:6] if valid else "",
        "location": compact[6:8] if valid else "",
        "branch": compact[8:] if valid and len(compact) > 8 else "",
        "reason": "" if valid else "malformed BIC",
    }


def luhn_check(number):
    digits = re.sub(r"\D", "", str(number or ""))
    if not 12 <= len(digits) <= 19:
        return False
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def card_brand(number):
    digits = re.sub(r"\D", "", str(number or ""))
    if digits.startswith("4"):
        return "Visa"
    if digits[:2] in {"51", "52", "53", "54", "55"} or 2221 <= int(digits[:4] or 0) <= 2720:
        return "Mastercard"
    if digits[:2] in {"34", "37"}:
        return "American Express"
    if digits.startswith(("6011", "65")):
        return "Discover"
    return "Unknown"


def validate_card(number):
    digits = re.sub(r"\D", "", str(number or ""))
    return {
        "valid": luhn_check(digits),
        "brand": card_brand(digits),
        "number": digits,
        "formatted": format_card(digits),
    }


def format_card(number):
    digits = re.sub(r"\D", "", str(number or ""))
    if digits.startswith(("34", "37")):
        return " ".join(p for p in [digits[:4], digits[4:10], digits[10:]] if p)
    return " ".join(digits[i : i + 4] for i in range(0, len(digits), 4))
