from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from datetime import date
from django.http import JsonResponse

"""
Small helpers that every tab uses: reading numbers and dates safely,
adding up lines, rounding the answer and returning a readable error.
"""

def to_decimal(value, name):
    try:
        number = Decimal(str(value).replace(",", "").strip())
    except InvalidOperation:
        raise ValueError(f"{name} must be a number")
    if not number.is_finite():
        raise ValueError(f"{name} must be a number")
    if number < 0:
        raise ValueError(f"{name} can not be negative")
    return number


def to_date(value, name):
    try:
        return date.fromisoformat(str(value).strip())
    except ValueError:
        raise ValueError(f"{name} must be a date written as YYYY-MM-DD")


def to_bool(value, name):
    value = str(value).strip().lower()
    if value == "true":
        return True
    if value == "false":
        return False
    raise ValueError(f"{name} must be true or false")


def total_of(lines):
    total = Decimal("0")
    for l in lines:
        total += l["amount"]
    return total


def error_response(message, status = 400):
    return JsonResponse({"error": message}, status = status)


def rounder(value): # rounds every Decimal to pence, inside dicts and lists too
    if isinstance(value, dict):
        rounded = {}
        for k, v in value.items():
            rounded[k] = rounder(v)
        return rounded
    if isinstance(value, list):
        empty = []
        for item in value:
            empty.append(rounder(item))
        return empty
    if isinstance(value, Decimal):
        return value.quantize(Decimal("0.01"), rounding = ROUND_HALF_UP)
    return value


def read_fields(request, fields, defaults):
    """
    Reads every field from the query string. A field with a default can be
    left out; a field without one is required.
    """
    values = {}
    for f in fields:
        raw = request.GET.get(f, "").strip()
        if raw == "":
            if f not in defaults:
                raise ValueError(f"{f} is required")
            raw = defaults[f]
        values[f] = raw
    return values
