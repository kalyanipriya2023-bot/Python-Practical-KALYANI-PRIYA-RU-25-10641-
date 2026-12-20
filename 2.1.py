

from billing_utils import generate_invoice


def main() -> None:
    inventory = {
        "P101": {"name": "Notebook", "price": 120.0, "stock": 50, "category": "Stationery"},
        "P102": {"name": "USB Hub", "price": 950.0, "stock": 20, "category": "Electronics"},
        "P103": {"name": "Desk Lamp", "price": 1450.0, "stock": 15, "category": "Home"},
    }
    promo_categories = {"Electronics", "Home"}
    cart = [("P101", 3), ("P102", 1), ("P103", 1)]

    for code, qty in cart:
        if inventory[code]["stock"] >= qty:
            inventory[code]["stock"] -= qty

    invoice = generate_invoice(inventory, cart, promo_categories, gst_rate=0.18)
    print(invoice)


if __name__ == "__main__":
    main()