"""Input validation. Each function asks again until the input is valid."""

MAX_VALUE = 100000


def get_choice(message, choices):
    """Return one of the allowed menu choices."""
    while True:
        choice = input(message).strip().lower()
        if choice in choices:
            return choice
        print("Invalid choice. Please enter one of:", ", ".join(choices))


def get_fruit_name(message):
    """Return a fruit name that contains only letters and spaces."""
    while True:
        name = " ".join(input(message).split()).title()
        if name.replace(" ", "").isalpha():
            return name
        print("Invalid name. Use letters only.")


def get_number(message):
    """Return a number greater than 0, rounded to 2 decimal places."""
    while True:
        text = input(message).strip()
        if text.replace(".", "", 1).isdecimal():
            number = round(float(text), 2)
            if 0 < number <= MAX_VALUE:
                return number
        print(f"Invalid input. Enter a number from 0.01 to {MAX_VALUE}.")
