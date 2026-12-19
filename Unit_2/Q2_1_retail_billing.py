# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 2 | Question: 2.1
# Modular Retail Inventory & Billing System
import math
from datetime import datetime
import billing_utils as bu

inventory = {
    "P101": {"name": "Rice 5kg",      "price": 320.0, "stock": 50, "category": "Grocery"},
    "P102": {"name": "Notebook",      "price": 60.0,  "stock": 200, "category": "Stationery"},
    "P103": {"name": "Headphones",    "price": 1499.0, "stock": 15, "category": "Electronics"},
    "P104": {"name": "Pen Pack",      "price": 90.0,  "stock": 100, "category": "Stationery"},
    "P105": {"name": "Cooking Oil 1L", "price": 180.0, "stock": 40, "category": "Grocery"},
}
PROMO_ITEMS = {"P102", "P105"}      # extra 5% off these items
PROMO_RATE = 0.05
cart = []                           # list of (code, qty)


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<16}{'Price':>9}{'Stock':>7}  Category")
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<16}{d['price']:>9.2f}{d['stock']:>7}  {d['category']}")


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("  Unknown product code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (in stock: {inventory[code]['stock']}).")
        return
    cart.append((code, qty))
    print(f"  Added {qty} x {inventory[code]['name']}")


def checkout():
    if not cart:
        print("  Cart is empty.")
        return
    lines, subtotal, promo_discount = [], 0.0, 0.0
    for code, qty in cart:
        d = inventory[code]
        amount = d["price"] * qty
        lines.append((d["name"], qty, d["price"], amount))
        subtotal += amount
        if code in PROMO_ITEMS:
            promo_discount += amount * PROMO_RATE
        d["stock"] -= qty

    bought_codes = {c for c, _ in cart}
    categories = {inventory[c]["category"] for c in bought_codes}     # unique categories
    promo_hit = bought_codes & PROMO_ITEMS                            # set intersection
    print("\nUnique categories purchased:", sorted(categories))
    print("Promotional items bought   :", sorted(promo_hit) or "None")
    print("Promo items NOT bought     :", sorted(PROMO_ITEMS - bought_codes) or "None")

    after_promo = subtotal - promo_discount
    tier_rate = bu.tiered_discount_rate(after_promo)
    tier_discount = after_promo * tier_rate
    taxable = after_promo - tier_discount
    gst = bu.apply_gst(taxable)
    bu.print_invoice(lines, subtotal, promo_discount, tier_rate, tier_discount, gst, taxable + gst)
    cart.clear()


def main():
    while True:
        print("\n1.Show inventory  2.Add to cart  3.Checkout  4.Exit")
        ch = input("Choice: ").strip()
        if ch == "1": show_inventory()
        elif ch == "2": add_to_cart()
        elif ch == "3": checkout()
        elif ch == "4": break
        else: print("  Invalid choice.")


if __name__ == "__main__":
    main()
