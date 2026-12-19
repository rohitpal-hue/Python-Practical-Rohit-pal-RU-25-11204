# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 2
# Question: 2.1

"""Modular Retail Inventory & Billing System"""
import math
from datetime import datetime
import billing_utils as bu

inventory = {
    "P101": {"name": "Laptop",     "price": 45000.0, "stock": 5,  "category": "Electronics"},
    "P102": {"name": "Mouse",      "price": 500.0,   "stock": 40, "category": "Electronics"},
    "P201": {"name": "Notebook",   "price": 60.0,    "stock": 200, "category": "Stationery"},
    "P202": {"name": "Pen Pack",   "price": 120.0,   "stock": 100, "category": "Stationery"},
    "P301": {"name": "Rice 5kg",   "price": 450.0,   "stock": 30, "category": "Grocery"},
}
promo_categories = {"Stationery", "Grocery"}     # set of promotional categories
cart = []                                        # list of (code, qty)
purchased_categories = set()


def show_inventory():
    print(f"{'Code':<6}{'Name':<12}{'Price':>10}{'Stock':>7}  Category")
    for code, it in inventory.items():
        print(f"{code:<6}{it['name']:<12}{it['price']:>10.2f}{it['stock']:>7}  {it['category']}")


def add_to_cart():
    code = input("Item code: ").strip().upper()
    if code not in inventory:
        print("  Unknown code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (available: {inventory[code]['stock']}).")
        return
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    purchased_categories.add(inventory[code]["category"])
    print(f"  Added {qty} x {inventory[code]['name']}")


def print_invoice():
    if not cart:
        print("  Cart is empty.")
        return
    subtotal, rate, disc, promo, gst, total = bu.compute_totals(cart, inventory, promo_categories)
    print("\n" + "=" * 52)
    print("INVOICE".center(52))
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 52)
    for code, qty in cart:
        it = inventory[code]
        print(f"{it['name']:<14}{qty:>4} x {it['price']:>9.2f} = {it['price'] * qty:>10.2f}")
    print("-" * 52)
    print(f"{'Subtotal':<38}{subtotal:>14.2f}")
    print(f"{f'Tier discount ({rate:.0%})':<38}{-disc:>14.2f}")
    print(f"{'Promo discount (5%)':<38}{-promo:>14.2f}")
    print(f"{f'GST ({bu.GST_RATE:.0%})':<38}{gst:>14.2f}")
    print(f"{'GRAND TOTAL':<38}{total:>14.2f}")
    print("=" * 52)
    print("Categories purchased:", sorted(purchased_categories))
    print("Promo categories bought (intersection):", sorted(purchased_categories & promo_categories))
    print("Promo categories missed (difference):", sorted(promo_categories - purchased_categories))
    print("Square root of total (math demo): %.2f" % math.sqrt(total))


while True:
    print("\n1. Show inventory  2. Add to cart  3. Print invoice  0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        show_inventory()
    elif ch == "2":
        add_to_cart()
    elif ch == "3":
        print_invoice()
    elif ch == "0":
        break
    else:
        print("  Invalid choice.")
