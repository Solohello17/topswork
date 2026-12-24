"""Fruit Store console application. Run this file to start."""

import logging

from controller import customer, fruit_manager, storage, validation

MAIN_MENU = """
        WELCOME TO FRUIT MARKET

        1) Manager
        2) Customer
        3) Exit
"""


def main():
    """Show the main menu until the user chooses to exit."""
    # Every transaction is written to the log file
    logging.basicConfig(
        filename=storage.LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

    while True:
        try:
            print(MAIN_MENU)
            role = validation.get_choice(
                "Select your Role : ", ["1", "2", "3"]
            )
            if role == "1":
                fruit_manager.show_menu()
            elif role == "2":
                customer.show_menu()
            else:
                break
        except (KeyboardInterrupt, EOFError):
            print()
            break
        except Exception as error:
            # An unexpected problem brings the user back to the main menu
            logging.error("Unexpected error: %s", error)
            print("Something went wrong. Please try again.")

    print("Thank you for visiting the Fruit Market.")


if __name__ == "__main__":
    main()
