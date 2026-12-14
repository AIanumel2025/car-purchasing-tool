from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.core.serializers.json import DjangoJSONEncoder

from shared.helpers import to_decimal, read_fields, error_response, rounder
from .costs import sorn_savings

"""
We now build the Django view for the SORN tab. It reads the yearly tax and insurance
and the months involved, calls the calculator and returns a JSON.
"""

@require_GET
def sorn_table(request):
    fields = ["annual_tax", "annual_insurance", "full_months_left", "months_off_road"]
    defaults = {"annual_insurance": "0", "full_months_left": "0"}

    try:
        values = read_fields(request, fields, defaults)
        try:
            full_months_left = int(values["full_months_left"])
            months_off_road = int(values["months_off_road"])
        except ValueError:
            return error_response("months must be whole numbers")

        result = sorn_savings(
            annual_tax = to_decimal(values["annual_tax"], "annual_tax"),
            annual_insurance = to_decimal(values["annual_insurance"], "annual_insurance"),
            full_months_left = full_months_left,
            months_off_road = months_off_road,
            )
    except ValueError as exc:
        return error_response(str(exc))

    return JsonResponse(rounder(result), status = 200, encoder = DjangoJSONEncoder)
