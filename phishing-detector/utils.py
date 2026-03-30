import re

def has_ip_address(url):
    return bool(re.search(r"\d+\.\d+\.\d+\.\d+", url))

def count_dots(url):
    return url.count('.')

def is_https(url):
    return url.startswith("https://")