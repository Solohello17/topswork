"""File handling: save and load the store data."""

import json
import os

BASE_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_FOLDER, "store_data.json")
LOG_FILE = os.path.join(BASE_FOLDER, "fruit_store.log")


def load_data():
    """Return the stock and transactions dictionaries from the file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"stock": {}, "transactions": {}}
    except json.JSONDecodeError:
        # Keep a copy of the damaged file so that no data is lost
        os.replace(DATA_FILE, DATA_FILE + ".bak")
        print("Data file was damaged. A backup copy has been saved.")
        return {"stock": {}, "transactions": {}}


def save_data(data):
    """Write the data dictionary to the file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
