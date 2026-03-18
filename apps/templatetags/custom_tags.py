from decimal import Decimal

from django.template import Library

register = Library()


@register.filter(is_safe=True)
def custom_intcomma(value):
    """
    Split the given number into groups of four digits from the left.
    For example, 1234412321342131 becomes '1234 4123 2134 2131'.
    """
    try:
        if not isinstance(value, (float, Decimal)):
            value = int(value)
    except (TypeError, ValueError):
        return value

    result = str(value)

    result_with_spaces = ' '.join([result[i:i + 4] for i in range(0, len(result), 4)])

    return result_with_spaces
