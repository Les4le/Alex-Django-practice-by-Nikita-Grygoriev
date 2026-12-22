from decimal import Decimal, InvalidOperation
from django import template
from django.utils import timezone

register = template.Library()


def _to_decimal(value):
    try:
        return Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return None


@register.filter(name="thursday_discount")
def thursday_discount(value):
    """Знижка 25% по четвергах для числових значень (без параметрів)."""
    amount = _to_decimal(value)
    if amount is None:
        return value

    # У Python weekday(): 0 = Пн, 1 = Вт, 2 = Ср, 3 = Чт, ..., 6 = Нд
    if timezone.localdate().weekday() == 3:
        return (amount * Decimal("0.75")).quantize(Decimal("0.01"))

    return amount


@register.filter(name="div_by_53")
def div_by_53(value):
    """Ділить числове значення на 53."""
    amount = _to_decimal(value)
    if amount is None:
        return value

    return (amount / Decimal("53")).quantize(Decimal("0.01"))


@register.filter(name="reverse_if_a")
def reverse_if_a(value):
    """Перевертає рядок, якщо в ньому є літера А/а."""
    if value is None:
        return ""

    text = str(value)
    if "а" in text.lower():  # кирилична 'а' / 'А'
        return text[::-1]

    return text
