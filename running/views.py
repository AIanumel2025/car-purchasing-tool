from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.core.serializers.json import DjangoJSONEncoder

from shared.helpers import to_decimal, read_fields, error_response, rounder
from purchase.views import read_car
from .costs import running_costs
from .data import electricity_price

"""
We now build the Django view for the running costs tab. It reads the car,
how it is used and the yearly budget, calls the calculator and returns a JSON.
"""

usage_fields = [
    "annual_miles",
    "mpg",
    "fuel_price",
    "miles_per_kwh",
    "electricity_price",
    "insurance",
    "servicing",
    "tyres",
    "breakdown",
    "parking",
    "ulez_days",
    "congestion_days",
    "other",
    ]

usage_defaults = {
    "mpg": "0", # not needed for an electric car
    "fuel_price": "0",
    "miles_per_kwh": "0", # only needed for an electric car
    "electricity_price": str(electricity_price["value"]),
    "servicing": "0",
    "tyres": "0",
    "breakdown": "0",
    "parking": "0",
    "ulez_days": "0",
    "congestion_days": "0",
    "other": "0",
    }


@require_GET
def running_table(request):
    try:
        car = read_car(request)
        values = read_fields(request, usage_fields + ["years", "annual_budget"], usage_defaults)

        usage = {}
        for f in usage_fields:
            usage[f] = to_decimal(values[f], f)

        try:
            years = int(values["years"])
        except ValueError:
            return error_response("years must be a whole number")

        result = running_costs(
            car = car,
            usage = usage,
            years = years,
            annual_budget = to_decimal(values["annual_budget"], "annual_budget"),
            )
    except ValueError as exc:
        return error_response(str(exc))

    return JsonResponse(rounder(result), status = 200, encoder = DjangoJSONEncoder)
