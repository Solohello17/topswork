"""Stock display used by both the manager and the customer."""


def show_stock(stock):
    """Print the stock as a table."""
    if not stock:
        print("No fruit is in stock yet.")
        return

    print(f"\n{'Fruit':<15}{'Qty (kg)':>10}{'Price per kg':>15}")
    print("-" * 40)
    for name, details in stock.items():
        print(f"{name:<15}{details['qty']:>10.2f}{details['price']:>15.2f}")
