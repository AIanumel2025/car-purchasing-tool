from decimal import Decimal
from datetime import date

# MOT

mot_fee = {
    "value": Decimal("54.85"), # the most a test centre can charge for a car
    "source": "https://www.gov.uk/getting-an-mot/mot-test-fees",
    }

first_mot_year = {
    "value": 3, # a car needs its first MOT by the 3rd anniversary of its registration
    "source": "https://www.gov.uk/getting-an-mot",
    }


# Fuel and electricity

litres_per_gallon = {
    "value": Decimal("4.54609"), # one UK (imperial) gallon
    "source": "https://www.legislation.gov.uk/ukpga/1985/72/schedule/1",
    }

pump_prices = "https://www.gov.uk/government/statistics/weekly-road-fuel-prices"

electricity_price = {
    "value": Decimal("32.69"), # pence per kWh, Ofgem price cap 1 January to 31 March 2027
    "source": "https://www.ofgem.gov.uk/your-energy-supply/your-energy-bill/energy-price-cap-unit-rates-and-standing-charges",
    }


# London charges (Transport for London)

ulez_daily_charge = {
    "value": Decimal("12.50"),
    "source": "https://tfl.gov.uk/modes/driving/ultra-low-emission-zone/cars",
    }

# cars that usually meet the ULEZ standard (Euro 4 petrol, Euro 6 diesel)
ulez_petrol_from = date(2006, 1, 1)
ulez_diesel_from = date(2015, 9, 1)

congestion_daily_charge = {
    "value": Decimal("18"),
    "source": "https://tfl.gov.uk/modes/driving/congestion-charge/congestion-charge-changes",
    }

congestion_daily_charge_electric = {
    "value": Decimal("13.50"), # electric cars registered for Auto Pay get 25% off
    "source": "https://tfl.gov.uk/modes/driving/congestion-charge/discounts-and-exemptions",
    }


# Legal duties that drive the "must have" running costs

insurance_required = {
    "value": "You must have at least third party insurance to drive on a public road. Driving uninsured can mean a £300 fixed penalty and 6 penalty points.",
    "source": "https://www.gov.uk/vehicle-insurance",
    }
