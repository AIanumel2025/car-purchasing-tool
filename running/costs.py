from decimal import Decimal
from datetime import timedelta
from vehicle_tax.tax import vehicle_tax_lines, full_years_between
from vehicle_tax.data import first_year_bands
from .data import (
    mot_fee,
    first_mot_year,
    litres_per_gallon,
    pump_prices,
    electricity_price,
    ulez_daily_charge,
    ulez_petrol_from,
    ulez_diesel_from,
    congestion_daily_charge,
    congestion_daily_charge_electric,
    insurance_required,
)

# Every row of the running cost table, in the order it is shown

rows = [
    {"key": "vehicle_tax", "label": "Vehicle tax", "source": first_year_bands["source"], "mandatory": True},
    {"key": "insurance", "label": "Insurance", "source": insurance_required["source"], "mandatory": True},
    {"key": "mot", "label": "MOT test", "source": mot_fee["source"], "mandatory": True},
    {"key": "fuel", "label": "Fuel or electricity", "source": pump_prices, "mandatory": False},
    {"key": "servicing", "label": "Servicing and repairs", "source": "your estimate", "mandatory": False},
    {"key": "tyres", "label": "Tyres", "source": "your estimate", "mandatory": False},
    {"key": "breakdown", "label": "Breakdown cover", "source": "your estimate", "mandatory": False},
    {"key": "parking", "label": "Parking and permits", "source": "your estimate", "mandatory": False},
    {"key": "ulez", "label": "London ULEZ charge", "source": ulez_daily_charge["source"], "mandatory": False},
    {"key": "congestion", "label": "London Congestion Charge", "source": congestion_daily_charge["source"], "mandatory": False},
    {"key": "other", "label": "Other (cleaning, tolls, etc.)", "source": "your estimate", "mandatory": False},
    ]


def add_years(start, years):
    try:
        return start.replace(year = start.year + years)
    except ValueError: # 29 February in a year that is not a leap year
        return start.replace(year = start.year + years, day = 28)


def fuel_cost(fuel_type, annual_miles, mpg, fuel_price, miles_per_kwh, electricity_pence):
    if fuel_type == "electric":
        if miles_per_kwh <= 0:
            raise ValueError("miles_per_kwh must be greater than 0")
        kwh = annual_miles / miles_per_kwh
        return kwh * electricity_pence / Decimal("100")

    if mpg <= 0:
        raise ValueError("mpg must be greater than 0")
    gallons = annual_miles / mpg
    litres = gallons * litres_per_gallon["value"]
    return litres * fuel_price / Decimal("100")


def ulez_compliant(fuel_type, registration_date):
    if fuel_type == "electric":
        return True
    if fuel_type == "diesel":
        return registration_date >= ulez_diesel_from
    return registration_date >= ulez_petrol_from # petrol and hybrid


def mot_due(registration_date, on_date):
    # the year in which the car reaches its 3rd birthday, and every year after
    last_day_of_year = add_years(on_date, 1) - timedelta(days = 1)
    age_at_end_of_year = full_years_between(registration_date, last_day_of_year)
    return age_at_end_of_year >= first_mot_year["value"]


"""
We define a function which returns the running costs for one year of ownership,
starting on on_date, as a dictionary of row key to amount.
"""

def costs_for_year(car, usage, on_date):
    tax_lines = vehicle_tax_lines(
        car["fuel_type"],
        car["registration_date"],
        car["co2"],
        car["engine_cc"],
        car["list_price"],
        on_date,
        )
    tax = Decimal("0")
    tax_names = []
    for t in tax_lines:
        tax += t["amount"]
        tax_names.append(t["name"])

    if mot_due(car["registration_date"], on_date):
        mot = mot_fee["value"]
    else:
        mot = Decimal("0")

    if ulez_compliant(car["fuel_type"], car["registration_date"]):
        ulez = Decimal("0")
    else:
        ulez = usage["ulez_days"] * ulez_daily_charge["value"]

    if car["fuel_type"] == "electric":
        congestion = usage["congestion_days"] * congestion_daily_charge_electric["value"]
    else:
        congestion = usage["congestion_days"] * congestion_daily_charge["value"]

    amounts = {
        "vehicle_tax": tax,
        "insurance": usage["insurance"],
        "mot": mot,
        "fuel": fuel_cost(
            car["fuel_type"],
            usage["annual_miles"],
            usage["mpg"],
            usage["fuel_price"],
            usage["miles_per_kwh"],
            usage["electricity_price"],
            ),
        "servicing": usage["servicing"],
        "tyres": usage["tyres"],
        "breakdown": usage["breakdown"],
        "parking": usage["parking"],
        "ulez": ulez,
        "congestion": congestion,
        "other": usage["other"],
        }

    return amounts, " + ".join(tax_names)


"""
We define a function running_costs(), which takes the car, how it is used,
the number of years you plan to keep it and your yearly budget.
It returns a table of yearly running costs, the totals and the assumptions.
"""

def running_costs(car, usage, years, annual_budget):
    if isinstance(years, bool) or not isinstance(years, int):
        raise ValueError("years must be a whole number")
    if years < 1 or years > 10:
        raise ValueError("years must be between 1 and 10")
    if usage["ulez_days"] > 366 or usage["congestion_days"] > 366:
        raise ValueError("days in a year can not be more than 366")

    yearly_results = []
    totals = {}
    for r in rows:
        totals[r["key"]] = Decimal("0")

    for i in range(years):
        on_date = add_years(car["purchase_date"], i)
        amounts, tax_detail = costs_for_year(car, usage, on_date)

        year_total = Decimal("0")
        for key, amount in amounts.items():
            totals[key] += amount
            year_total += amount

        yearly_results.append({
            "year": i + 1,
            "starts": on_date.isoformat(),
            "amounts": amounts,
            "tax_detail": tax_detail,
            "total": year_total,
            "monthly": year_total / Decimal("12"),
            "within_budget": year_total <= annual_budget,
            })

    grand_total = Decimal("0")
    for amount in totals.values():
        grand_total += amount

    return {
        "rows": rows,
        "yearly_results": yearly_results,
        "totals": totals,
        "grand_total": grand_total,
        "average_per_year": grand_total / Decimal(years),
        "annual_budget": annual_budget,
        "ulez_compliant": ulez_compliant(car["fuel_type"], car["registration_date"]),
        "assumptions": assumptions(car),
        }


def assumptions(car):
    items = [
        insurance_required,
        {
            "value": "Vehicle tax uses the 2026/27 rates for every year. Rates usually rise with inflation each April. Year 1 is the same payment shown on the Purchase tab.",
            "source": first_year_bands["source"],
        },
        {
            "value": f"An MOT is needed every year from the car's 3rd birthday, at the maximum fee of £{mot_fee['value']}. Many garages charge less.",
            "source": first_mot_year["source"],
        },
        {
            "value": "Fuel cost = miles ÷ mpg × 4.54609 litres per gallon × pump price. Hybrids use the petrol formula with their real-world mpg.",
            "source": litres_per_gallon["source"],
        },
        {
            "value": "Enter today's pump price. The weekly UK average is published by the government.",
            "source": pump_prices,
        },
        {
            "value": f"Electric cars default to home charging at the Ofgem price cap ({electricity_price['value']}p per kWh). Public rapid chargers cost more.",
            "source": electricity_price["source"],
        },
        {
            "value": "ULEZ compliance is estimated from the registration date (petrol from 2006, diesel from September 2015). Check the exact car on the TfL vehicle checker.",
            "source": ulez_daily_charge["source"],
        },
        {
            "value": "Insurance, servicing, tyres, breakdown cover and parking are your own estimates or quotes, kept the same each year.",
            "source": "your estimate",
        },
        {
            "value": "Depreciation and finance interest are not included.",
            "source": "tool scope",
        },
    ]
    return items
