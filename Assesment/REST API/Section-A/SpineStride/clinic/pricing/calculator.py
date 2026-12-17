
from .exceptions import InvalidBookingError


def pain_relief_price(sessions):
    return 450 * sessions


def sports_rehab_price(sessions):

    price = 600 * sessions

    if sessions >= 6:
        discount = price * 10 / 100
        price = price - discount

    return price


def post_surgery_price(sessions):
    return 900 + (sessions - 1) * 500


def home_visit_price(sessions):
    return 250 * sessions


def calculate_total(rehab_type, sessions, home_visit=False):

    if sessions <= 0:
        raise InvalidBookingError("Sessions must be greater than zero")

    if rehab_type == "pain":

        if sessions > 10:
            raise InvalidBookingError("Maximum 10 sessions allowed")

        total = pain_relief_price(sessions)

    elif rehab_type == "sports":

        if sessions > 12:
            raise InvalidBookingError("Maximum 12 sessions allowed")

        total = sports_rehab_price(sessions)

    elif rehab_type == "post_surgery":

        if sessions > 8:
            raise InvalidBookingError("Maximum 8 sessions allowed")

        total = post_surgery_price(sessions)

    else:
        raise InvalidBookingError("Invalid rehab type")

    if home_visit:

        if rehab_type != "post_surgery":
            raise InvalidBookingError(
                "Home visits are only for post-surgery rehab."
            )

        total = total + home_visit_price(sessions)

    return total
