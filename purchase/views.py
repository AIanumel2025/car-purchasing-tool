from datetime import date
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.core.serializers.json import DjangoJSONEncoder

from shared.helpers import to_decimal, to_date, read_fields, error_response, rounder
from .costs import purchase_costs

"""
We now build the Django view for the purchase tab. It reads the car details
and the seller's fees, calls the calculator and returns a JSON.
"""

car_fields = [
    "make",
    "model",
    "price",
    "list_price",
    "condition",
    "registration_date",
    "purchase_date",
    "fuel_type",
    "co2",
    "engine_cc",
    ]

car_defaults = {
    "list_price": "", # left blank means the same as the price
    "registration_date": "", # not needed for a new car
    "purchase_date": "", # left blank means today
    "co2": "0",
    "engine_cc": "0",
    }


def read_car(request):
    """Reads the car details that every tab shares. Raises ValueError on bad input."""
    values = read_fields(request, car_fields, car_defaults)

    price = to_decimal(values["price"], "price")
    if values["list_price"] == "":
        list_price = price
    else:
        list_price = to_decimal(values["list_price"], "list_price")

    if values["purchase_date"] == "":
        purchase_date = date.today()
    else:
        purchase_date = to_date(values["purchase_date"], "purchase_date")

    condition = values["condition"].lower()
    if condition == "new":
        registration_date = purchase_date
    elif values["registration_date"] == "":
        raise ValueError("registration_date is required for a used car")
    else:
        registration_date = to_date(values["registration_date"], "registration_date")

    try:
        co2 = int(values["co2"])
        engine_cc = int(values["engine_cc"])
    except ValueError:
        raise ValueError("co2 and engine_cc must be whole numbers")

    return {
        "make": values["make"],
        "model": values["model"],
        "price": price,
        "list_price": list_price,
        "condition": condition,
        "registration_date": registration_date,
        "purchase_date": purchase_date,
        "fuel_type": values["fuel_type"].lower(),
        "co2": co2,
        "engine_cc": engine_cc,
        }


@require_GET
def purchase_table(request):
    fee_fields = ["seller", "budget", "admin_fee", "delivery_fee", "buyer_premium_percent", "history_check"]
    fee_defaults = {"admin_fee": "0", "delivery_fee": "0", "buyer_premium_percent": "0", "history_check": "0"}

    # we read the inputs and call purchase_costs(), catching bad input
    try:
        car = read_car(request)
        values = read_fields(request, fee_fields, fee_defaults)
        result = purchase_costs(
            car = car,
            seller = values["seller"].lower(),
            budget = to_decimal(values["budget"], "budget"),
            admin_fee = to_decimal(values["admin_fee"], "admin_fee"),
            delivery_fee = to_decimal(values["delivery_fee"], "delivery_fee"),
            buyer_premium_percent = to_decimal(values["buyer_premium_percent"], "buyer_premium_percent"),
            history_check = to_decimal(values["history_check"], "history_check"),
            )
    except ValueError as exc:
        return error_response(str(exc))

    return JsonResponse(rounder(result), status = 200, encoder = DjangoJSONEncoder)
