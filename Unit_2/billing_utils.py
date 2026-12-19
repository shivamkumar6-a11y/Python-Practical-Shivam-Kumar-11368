# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 2 | Question: 2.1 (helper module)
import math
from datetime import datetime

GST_RATE = 0.18


def tiered_discount_rate(subtotal):
    """Tiered discount: 10% >= 5000, 5% >= 2000, else 0."""
    if subtotal >= 5000:
        return 0.10
    if subtotal >= 2000:
        return 0.05
    return 0.0


def apply_gst(amount, rate=GST_RATE):
    return amount * rate


def print_invoice(lines, subtotal, promo_discount, tier_rate, tier_discount, gst, total):
    print("\n" + "=" * 52)
    print("               RETAIL INVOICE")
    print("  Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 52)
    print(f"{'Item':<18}{'Qty':>5}{'Price':>10}{'Amount':>12}")
    print("-" * 52)
    for name, qty, price, amount in lines:
        print(f"{name:<18}{qty:>5}{price:>10.2f}{amount:>12.2f}")
    print("-" * 52)
    print(f"{'Subtotal':<35}{subtotal:>17.2f}")
    print(f"{'Promo discount':<35}{-promo_discount:>17.2f}")
    print(f"{f'Tier discount ({tier_rate * 100:.0f}%)':<35}{-tier_discount:>17.2f}")
    print(f"{f'GST ({GST_RATE * 100:.0f}%)':<35}{gst:>17.2f}")
    print("=" * 52)
    print(f"{'GRAND TOTAL (rounded up)':<35}{math.ceil(total):>17.2f}")
    print("=" * 52)
