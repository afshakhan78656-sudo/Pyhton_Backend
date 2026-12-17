
import logging

logging.basicConfig(
    filename="booking.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def log_booking(message):
    logging.info(message)
