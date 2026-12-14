from decimal import Decimal
from shared.helpers import total_of
from .data import sorn_fee, no_tax_no_sorn_fine, using_sorn_car_fine, rules, tax_refund, make_a_sorn

"""
We define a function sorn_savings(), which takes the yearly vehicle tax and insurance,
the full months of tax left and how long the car will be off the road.
It returns what a SORN costs, the refund and what you save, each with its source.
"""

def sorn_savings(annual_tax, annual_insurance, full_months_left, months_off_road):
    for name, value in [("full_months_left", full_months_left), ("months_off_road", months_off_road)]:
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"{name} must be a whole number")
        if value < 0:
            raise ValueError(f"{name} can not be negative")
    if full_months_left > 11:
        raise ValueError("full_months_left can not be more than 11, a refund is for whole months left after this one")
    if months_off_road > 120:
        raise ValueError("months_off_road can not be more than 120")

    monthly_tax = annual_tax / Decimal("12")
    monthly_insurance = annual_insurance / Decimal("12")

    refund = monthly_tax * full_months_left
    tax_saved = monthly_tax * months_off_road
    insurance_saved = monthly_insurance * months_off_road

    savings = [
        {"name": "vehicle tax you do not pay while off the road", "amount": tax_saved, "source": make_a_sorn},
        {"name": "insurance you can stop while off the road", "amount": insurance_saved, "source": rules[7]["source"]},
        ]

    return {
        "inputs": {
            "annual_tax": annual_tax,
            "annual_insurance": annual_insurance,
            "full_months_left": full_months_left,
            "months_off_road": months_off_road,
            },
        "sorn_fee": sorn_fee,
        "refund": {"value": refund, "source": tax_refund},
        "savings": savings,
        "total_saved": total_of(savings),
        "penalties": [
            {"name": "car neither taxed nor SORN (automatic)", "amount": no_tax_no_sorn_fine["value"], "source": no_tax_no_sorn_fine["source"]},
            {"name": "using a SORN car on the road (up to, by a court)", "amount": using_sorn_car_fine["value"], "source": using_sorn_car_fine["source"]},
            ],
        "rules": rules,
        }
