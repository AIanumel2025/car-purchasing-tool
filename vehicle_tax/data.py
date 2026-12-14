from decimal import Decimal
from datetime import date

# Vehicle tax (Vehicle Excise Duty, VED) rates for the 2026/27 tax year.
# They apply to vehicle tax taken out on or after 1 April 2026.

budget_annex = "https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances"
rates_2017_on = "https://www.gov.uk/vehicle-tax-rate-tables"
rates_2001_to_2017 = "https://www.gov.uk/vehicle-tax-rate-tables/rates-for-cars-registered-on-or-after-1-march-2001"
rates_before_2001 = "https://www.gov.uk/vehicle-tax-rate-tables/rates-for-cars-and-light-goods-vehicles-registered-before-1-march-2001"
electric_rules = "https://www.gov.uk/guidance/vehicle-tax-for-electric-and-low-emissions-vehicles"
exempt_vehicles = "https://www.gov.uk/vehicle-exempt-from-vehicle-tax"


# The dates that decide which set of rules a car falls under

date_co2_rules_start = date(2001, 3, 1)    # cars from this date are taxed on CO2 bands A to M
date_current_rules_start = date(2017, 4, 1)  # cars from this date pay a first year rate, then the standard rate
date_ev_threshold_change = date(2026, 4, 1)  # zero emission cars from this date get the higher supplement threshold
date_band_k_cap = date(2006, 3, 23)  # cars registered before this date stop at band K

historic_cutoff = {
    "value": date(1986, 1, 1), # built more than 40 years ago, rolling forward each 1 April
    "source": exempt_vehicles,
    }


# Cars registered on or after 1 April 2017

# first year rate, paid once when a new car is first registered
# each band is (highest g/km in the band, rate)
first_year_bands = {
    "value": [
        (0, Decimal("10")),
        (50, Decimal("115")),
        (75, Decimal("135")),
        (90, Decimal("280")),
        (100, Decimal("365")),
        (110, Decimal("405")),
        (130, Decimal("455")),
        (150, Decimal("560")),
        (170, Decimal("1410")),
        (190, Decimal("2270")),
        (225, Decimal("3420")),
        (255, Decimal("4850")),
        (None, Decimal("5690")), # None means "over 255 g/km"
        ],
    "source": budget_annex,
    }

standard_rate = {
    "value": Decimal("200"),
    "source": rates_2017_on,
    }

expensive_car_supplement = {
    "value": Decimal("440"),
    "source": rates_2017_on,
    }

# the supplement applies from the 2nd to the 6th year the car is taxed
supplement_first_year = 2
supplement_last_year = 6

supplement_threshold = {
    "value": Decimal("40000"), # list price must be more than this
    "source": rates_2017_on,
    }

supplement_threshold_zero_emission = {
    "value": Decimal("50000"), # zero emission cars registered on or after 1 April 2026
    "source": electric_rules,
    }


# Cars registered between 1 March 2001 and 31 March 2017 (bands A to M)

co2_bands_2001_to_2017 = {
    "value": [
        ("A", 100, Decimal("20")),
        ("B", 110, Decimal("20")),
        ("C", 120, Decimal("35")),
        ("D", 130, Decimal("170")),
        ("E", 140, Decimal("200")),
        ("F", 150, Decimal("225")),
        ("G", 165, Decimal("275")),
        ("H", 175, Decimal("325")),
        ("I", 185, Decimal("360")),
        ("J", 200, Decimal("410")),
        ("K", 225, Decimal("445")),
        ("L", 255, Decimal("760")),
        ("M", None, Decimal("790")),
        ],
    "source": rates_2001_to_2017,
    }


# Cars registered before 1 March 2001 (by engine size)

small_engine_limit = {
    "value": 1549, # cc
    "source": rates_before_2001,
    }

small_engine_rate = {
    "value": Decimal("230"),
    "source": rates_before_2001,
    }

large_engine_rate = {
    "value": Decimal("375"),
    "source": rates_before_2001,
    }
