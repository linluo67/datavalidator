import re


def is_email(value):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, str(value)))


def is_phone(value):
    pattern = r'^1[3-9]\d{9}$'
    return bool(re.match(pattern, str(value)))


def is_url(value):
    pattern = r'^https?://[^\s/$.?#].[^\s]*$'
    return bool(re.match(pattern, str(value)))


def is_id_card(value):
    pattern = r'^\d{17}[\dXx]$'
    return bool(re.match(pattern, str(value)))


def is_ip_address(value):
    pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
    if not re.match(pattern, str(value)):
        return False
    parts = str(value).split('.')
    return all(0 <= int(p) <= 255 for p in parts)


def is_chinese(value):
    pattern = r'^[\u4e00-\u9fa5]+$'
    return bool(re.match(pattern, str(value)))
