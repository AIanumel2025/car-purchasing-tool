from decimal import Decimal
from shared.helpers import total_of
from .data import (
    date_co2_rules_start,
    date_current_rules_start,
    date_ev_threshold_change,
    date_band_k_cap,
    historic_cutoff,
    first_year_bands,
    standard_rate,
    expensive_car_supplement,
    supplement_first_year,
    supplement_last_year,
    supplement_threshold,
    supplement_threshold_zero_emission,
    co2_bands_2001_to_2017,
    small_engine_limit,
    small_engine_rate,
    large_engine_rate,
)

fuel_types = ["petrol", "diesel", "hybrid", "electric"]


def full_years_between(start, end):
    years = end.year - start.year
    if (end.month, end.day) < (start.month, start.day): # birthday not reached yet this year
        years -= 1
    return max(0, years)


"""
The tax year number tells us how many times the car has been taxed.
1 is the first year after registration, 2 the second year, and so on.
"""

def tax_year_number(registration_date, on_date):
    return full_years_between(registration_date, on_date) + 1


def first_year_rate(co2):
    for highest, rate in first_year_bands["value"]:
        if highest is None or co2 <= highest:
            return rate


def band_2001_to_2017(co2, registration_date):
    for letter, highest, rate in co2_bands_2001_to_2017["value"]:
        if highest is None or co2 <= highest:
            band_letter, band_rate = letter, rate
            break

    # cars registered before 23 March 2006 never go above band K
    if registration_date < date_band_k_cap and band_letter in ["L", "M"]:
        for letter, highest, rate in co2_bands_2001_to_2017["value"]:
            if letter == "K":
                band_letter, band_rate = letter, rate

    return band_letter, band_rate


def supplement_applies(fuel_type, registration_date, list_price, year_number):
    if year_number < supplement_first_year or year_number > supplement_last_year:
        return False

    if fuel_type == "electric" and registration_date >= date_ev_threshold_change:
        threshold = supplement_threshold_zero_emission
    else:
        threshold = supplement_threshold

    return list_price > threshold["value"]


"""
We define a function which returns the vehicle tax for one 12 month period
starting on on_date. It picks the right set of rules from the registration date.
It returns a list of lines (name, amount, source), so the working is shown.
"""

def vehicle_tax_lines(fuel_type, registration_date, co2, engine_cc, list_price, on_date):
    if fuel_type not in fuel_types:
        raise ValueError(f"fuel type must be one of {', '.join(fuel_types)}")
    if co2 < 0:
        raise ValueError("CO2 can not be negative")
    if fuel_type == "electric":
        co2 = 0 # zero emission cars have no tailpipe CO2
    if registration_date > on_date:
        raise ValueError("registration date can not be after the purchase date")

    # historic vehicles (built over 40 years ago) pay nothing
    if registration_date < historic_cutoff["value"]:
        return [{
            "name": "vehicle tax (historic vehicle, exempt)",
            "amount": Decimal("0"),
            "source": historic_cutoff["source"],
            }]

    # registered before 1 March 2001: rate depends on engine size
    if registration_date < date_co2_rules_start:
        if engine_cc <= small_engine_limit["value"]:
            rate = small_engine_rate
        else:
            rate = large_engine_rate
        return [{
            "name": f"vehicle tax (pre-2001 car, {engine_cc}cc engine)",
            "amount": rate["value"],
            "source": rate["source"],
            }]

    # registered 1 March 2001 to 31 March 2017: rate depends on CO2 band
    if registration_date < date_current_rules_start:
        letter, rate = band_2001_to_2017(co2, registration_date)
        return [{
            "name": f"vehicle tax (band {letter}, {co2} g/km)",
            "amount": rate,
            "source": co2_bands_2001_to_2017["source"],
            }]

    # registered on or after 1 April 2017
    year_number = tax_year_number(registration_date, on_date)

    if year_number == 1 and registration_date == on_date: # brand new car, first registration
        return [{
            "name": f"first year vehicle tax ({co2} g/km)",
            "amount": first_year_rate(co2),
            "source": first_year_bands["source"],
            }]

    lines = [{
        "name": "vehicle tax (standard rate)",
        "amount": standard_rate["value"],
        "source": standard_rate["source"],
        }]

    if supplement_applies(fuel_type, registration_date, list_price, year_number):
        lines.append({
            "name": "expensive car supplement",
            "amount": expensive_car_supplement["value"],
            "source": expensive_car_supplement["source"],
            })

    return lines


def vehicle_tax_total(fuel_type, registration_date, co2, engine_cc, list_price, on_date):
    lines = vehicle_tax_lines(fuel_type, registration_date, co2, engine_cc, list_price, on_date)
    return total_of(lines)
