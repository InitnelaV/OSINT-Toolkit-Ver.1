import re


def detect_type(value):

    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    ip_pattern = r'^(\d{1,3}\.){3}\d{1,3}$'

    domain_pattern = r'^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if re.match(email_pattern, value):

        return "email"

    elif re.match(ip_pattern, value):

        return "ip"

    elif re.match(domain_pattern, value):

        return "domain"

    else:

        return "username"