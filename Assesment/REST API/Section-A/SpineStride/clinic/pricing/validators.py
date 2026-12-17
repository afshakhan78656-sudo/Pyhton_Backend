
import re


def validate_patient_name(name):

    pattern = r"^[A-Za-z ]+$"

    if re.match(pattern, name):
        return True

    return False


def validate_mobile(mobile):

    pattern = r"^[6-9][0-9]{9}$"

    if re.match(pattern, mobile):
        return True

    return False
