"""Record every transaction in the dictionary and the log file."""

import logging
from datetime import datetime


def add_transaction(data, action, fruit, qty, price):
    """Add one transaction to the transactions dictionary."""
    number = str(len(data["transactions"]) + 1)
    data["transactions"][number] = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "fruit": fruit,
        "qty": qty,
        "price": price,
    }
    logging.info("%s: %s, qty %s kg, price %s", action, fruit, qty, price)
