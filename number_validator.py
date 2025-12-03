def is_positive(value):
    try:
        return float(value) > 0
    except (TypeError, ValueError):
        return False


def is_negative(value):
    try:
        return float(value) < 0
    except (TypeError, ValueError):
        return False


def is_integer(value):
    try:
        return float(value) == int(float(value))
    except (TypeError, ValueError):
        return False


def in_range(value, min_val, max_val):
    try:
        num = float(value)
        return min_val <= num <= max_val
    except (TypeError, ValueError):
        return False


def is_even(value):
    try:
        num = int(float(value))
        return num % 2 == 0
    except (TypeError, ValueError):
        return False


def is_odd(value):
    try:
        num = int(float(value))
        return num % 2 == 1
    except (TypeError, ValueError):
        return False
