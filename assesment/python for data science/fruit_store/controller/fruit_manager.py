"""Fruit Manager module: add, view and update fruit stock."""

from controller import storage, validation
from controller.stock import show_stock
from controller.transactions import add_transaction

MENU = """
        Fruit Market Manager

        1) Add Fruit Stock
        2) View Fruit Stock
        3) Update Fruit Stock
"""


def add_stock():
    """Add a new fruit to the stock."""
    print("ADD FRUIT STOCK")
    data = storage.load_data()
    name = validation.get_fruit_name("Enter fruit name : ")

    # An existing fruit must be changed through the update option
    if name in data["stock"]:
        print(name, "is already in stock. Use Update Fruit Stock.")
        return

    qty = validation.get_number("Enter qty (in kg) : ")
    price = validation.get_number("Enter price (per kg) : ")

    data["stock"][name] = {"qty": qty, "price": price}
    add_transaction(data, "ADD", name, qty, price)
    storage.save_data(data)
    print(name, "added successfully.")


def view_stock():
    """Show all fruits in the stock."""
    print("VIEW FRUIT STOCK")
    show_stock(storage.load_data()["stock"])


def update_stock():
    """Change the quantity and price of a fruit."""
    print("UPDATE FRUIT STOCK")
    data = storage.load_data()
    name = validation.get_fruit_name("Enter fruit name : ")

    if name not in data["stock"]:
        print(name, "is not in stock. Use Add Fruit Stock.")
        return

    qty = validation.get_number("Enter new qty (in kg) : ")
    price = validation.get_number("Enter new price (per kg) : ")

    data["stock"][name] = {"qty": qty, "price": price}
    add_transaction(data, "UPDATE", name, qty, price)
    storage.save_data(data)
    print(name, "updated successfully.")


def show_menu():
    """Run the manager menu until the user chooses to go back."""
    actions = {"1": add_stock, "2": view_stock, "3": update_stock}

    while True:
        print(MENU)
        choice = validation.get_choice("Enter your choice : ", list(actions))
        actions[choice]()

        more = validation.get_choice(
            "Do you want to perform more operations (y/n) : ", ["y", "n"]
        )
        if more == "n":
            break
