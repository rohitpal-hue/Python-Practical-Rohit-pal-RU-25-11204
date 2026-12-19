# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 2
# Question: 2.1 (helper module)

"""Helper module for the retail billing system"""
import math

GST_RATE = 0.18


def tiered_discount(subtotal):
    """Return discount rate based on subtotal."""
    if subtotal >= 10000:
        return 0.15
    if subtotal >= 5000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def round_up(amount):
    """Round up to 2 decimals using math.ceil."""
    return math.ceil(amount * 100) / 100


def compute_totals(cart, inventory, promo_categories):
    subtotal = sum(inventory[c]["price"] * q for c, q in cart)
    rate = tiered_discount(subtotal)
    discount = round_up(subtotal * rate)
    promo_extra = 0.0
    for code, qty in cart:                       # extra 5% on promo categories
        if inventory[code]["category"] in promo_categories:
            promo_extra += inventory[code]["price"] * qty * 0.05
    promo_extra = round_up(promo_extra)
    taxable = subtotal - discount - promo_extra
    gst = round_up(taxable * GST_RATE)
    return subtotal, rate, discount, promo_extra, gst, round_up(taxable + gst)
