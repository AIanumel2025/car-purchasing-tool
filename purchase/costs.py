from decimal import Decimal
from shared.helpers import total_of
from vehicle_tax.tax import vehicle_tax_lines
from .data import (
    first_registration_fee,
    change_of_keeper_fee,
    vehicle_tax_does_not_transfer,
    seller_types,
    used_car_checks,
)

"""
We define a function purchase_costs(), which takes the car, who sells it,
the seller's fees and the buyer's budget. It returns every cost due when
you buy the car (each with its source), the total, and whether it fits the budget.
"""

def seller_fee_lines(seller, admin_fee, delivery_fee, buyer_premium_percent, history_check, price):
    lines = []
    fees = seller_types[seller]["fees"]

    if "admin_fee" in fees and admin_fee > 0:
        lines.append({"name": "dealer admin fee", "amount": admin_fee, "source": "set by the seller"})
    if "delivery_fee" in fees and delivery_fee > 0:
        lines.append({"name": "delivery fee", "amount": delivery_fee, "source": "set by the seller"})
    if "buyer_premium" in fees and buyer_premium_percent > 0:
        premium = price * buyer_premium_percent / Decimal("100")
        lines.append({"name": f"buyer's premium ({buyer_premium_percent}%)", "amount": premium, "source": "set by the auction house"})
    if "history_check" in fees and history_check > 0:
        lines.append({"name": "vehicle history check", "amount": history_check, "source": used_car_checks})

    return lines


def purchase_costs(car, seller, budget, admin_fee, delivery_fee, buyer_premium_percent, history_check):
    if seller not in seller_types:
        raise ValueError(f"seller must be one of {', '.join(seller_types)}")
    if car["condition"] not in ["new", "used"]:
        raise ValueError("condition must be new or used")
    if car["condition"] == "new" and not seller_types[seller]["can_sell_new"]:
        raise ValueError("a brand new car can only be bought from a dealer")
    if buyer_premium_percent > 100:
        raise ValueError("buyer's premium percent can not be more than 100")

    price = car["price"]
    if car["condition"] == "new":
        registration_date = car["purchase_date"] # a new car is registered on the day you buy it
    else:
        registration_date = car["registration_date"]

    lines = [{
        "name": f"price of the {car['make']} {car['model']}",
        "amount": price,
        "source": "agreed with the seller",
        }]

    lines.extend(seller_fee_lines(seller, admin_fee, delivery_fee, buyer_premium_percent, history_check, price))

    if car["condition"] == "new":
        lines.append({
            "name": "first registration fee",
            "amount": first_registration_fee["value"],
            "source": first_registration_fee["source"],
            })
    else:
        lines.append({
            "name": "register yourself as the new keeper (V5C)",
            "amount": change_of_keeper_fee["value"],
            "source": change_of_keeper_fee["source"],
            })

    # vehicle tax never passes to a new keeper, so you tax the car before you drive it away
    tax_lines = vehicle_tax_lines(
        car["fuel_type"],
        registration_date,
        car["co2"],
        car["engine_cc"],
        car["list_price"],
        car["purchase_date"],
        )
    for t in tax_lines:
        t["name"] = t["name"] + ", first 12 months"
    lines.extend(tax_lines)

    total = total_of(lines)
    extras = total - price # everything that is not the price itself

    return {
        "inputs": {
            "make": car["make"],
            "model": car["model"],
            "condition": car["condition"],
            "seller": seller,
            "seller_label": seller_types[seller]["label"],
            "registration_date": registration_date.isoformat(),
            },
        "lines": lines,
        "total": total,
        "budget": budget,
        "left_in_budget": budget - total,
        "within_budget": total <= budget,
        "highest_price_in_budget": highest_price(budget, extras, seller, buyer_premium_percent, price),
        "notes": seller_types[seller]["notes"] + [{
            "text": "Vehicle tax does not transfer with the car. You must tax it in your name before driving it.",
            "source": vehicle_tax_does_not_transfer,
            }],
        }


"""
The highest car price that still fits the budget, if every other cost stays the same.
At an auction the buyer's premium grows with the price, so we take it out first.
"""

def highest_price(budget, extras, seller, buyer_premium_percent, price):
    premium = Decimal("0")
    if "buyer_premium" in seller_types[seller]["fees"]:
        premium = price * buyer_premium_percent / Decimal("100")

    fixed_extras = extras - premium
    room = budget - fixed_extras
    if "buyer_premium" in seller_types[seller]["fees"]:
        room = room / (Decimal("1") + buyer_premium_percent / Decimal("100"))

    return max(Decimal("0"), room)
