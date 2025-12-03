import re


def is_not_empty(value):
    if value is None:
        return False
    if isinstance(value, str):
        return len(value.strip()) > 0
    return bool(value)


def is_type(value, expected_type):
    return isinstance(value, expected_type)


def has_length(value, min_len=None, max_len=None):
    try:
        length = len(value)
        if min_len is not None and length < min_len:
            return False
        if max_len is not None and length > max_len:
            return False
        return True
    except TypeError:
        return False


def matches_regex(value, pattern):
    try:
        return bool(re.match(pattern, str(value)))
    except re.error:
        return False


def is_in_list(value, allowed_list):
    return value in allowed_list


def is_unique(values):
    try:
        return len(values) == len(set(values))
    except TypeError:
        return False
