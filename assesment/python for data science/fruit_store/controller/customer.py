"""Customer module: view fruits and buy them."""

from controller import storage, validation
from controller.stock import show_stock
from controller.transactions import add_transaction

MENU = """
        Fruit Market Customer

        1) View Fruits
        2) Buy Fruit
"""


def view_fruits():
    """Show all fruits available to buy."""
    print("AVAILABLE FRUITS")
    show_stock(storage.load_data()["stock"])


def buy_fruit():
    """Sell a fruit to the customer and reduce the stock."""
    print("BUY FRUIT")
    data = storage.load_data()
    name = validation.get_fruit_name("Enter fruit name : ")

    details = data["stock"].get(name)
    if details is None or details["qty"] == 0:
        print("Sorry,", name, "is not available.")
        return

    qty = validation.get_number("Enter qty (in kg) : ")

    # The customer cannot buy more than the available quantity
    if qty > details["qty"]:
        print(f"Sorry, only {details['qty']:.2f} kg is available.")
        return

    amount = round(qty * details["price"], 2)
    details["qty"] = round(details["qty"] - qty, 2)

    add_transaction(data, "BUY", name, qty, details["price"])
    storage.save_data(data)
    print(f"You bought {qty:.2f} kg of {name}. Total bill : {amount:.2f}")


def show_menu():
    """Run the customer menu until the user chooses to go back."""
    actions = {"1": view_fruits, "2": buy_fruit}

    while True:
        print(MENU)
        choice = validation.get_choice("Enter your choice : ", list(actions))
        actions[choice]()

        more = validation.get_choice(
            "Do you want to perform more operations (y/n) : ", ["y", "n"]
        )
        if more == "n":
            break
