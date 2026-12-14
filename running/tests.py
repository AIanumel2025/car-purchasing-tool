from django.test import TestCase
from decimal import Decimal
from datetime import date
from .costs import fuel_cost, ulez_compliant, mot_due, running_costs


def make_usage(**changes):
    usage = {
        "annual_miles": Decimal("8000"),
        "mpg": Decimal("50"),
        "fuel_price": Decimal("140"),
        "miles_per_kwh": Decimal("4"),
        "electricity_price": Decimal("32.69"),
        "insurance": Decimal("600"),
        "servicing": Decimal("200"),
        "tyres": Decimal("100"),
        "breakdown": Decimal("50"),
        "parking": Decimal("0"),
        "ulez_days": Decimal("0"),
        "congestion_days": Decimal("0"),
        "other": Decimal("0"),
        }
    usage.update(changes)
    return usage


def make_car(fuel_type = "petrol", registration_date = date(2019, 5, 1)):
    return {
        "make": "Ford", "model": "Fiesta",
        "price": Decimal("9000"), "list_price": Decimal("9000"),
        "condition": "used",
        "registration_date": registration_date,
        "purchase_date": date(2026, 12, 14),
        "fuel_type": fuel_type, "co2": 110, "engine_cc": 1000,
        }


class FuelCostTests(TestCase):
    def test_petrol(self):
        # 5000 miles / 50 mpg = 100 gallons = 454.609 litres x £1.40
        self.assertEqual(fuel_cost("petrol", Decimal("5000"), Decimal("50"), Decimal("140"), 0, 0), Decimal("636.45260"))

    def test_electric(self):
        # 8000 miles / 4 miles per kWh = 2000 kWh x 30p
        self.assertEqual(fuel_cost("electric", Decimal("8000"), 0, 0, Decimal("4"), Decimal("30")), Decimal("600"))

    def test_zero_mpg(self):
        with self.assertRaises(ValueError):
            fuel_cost("petrol", Decimal("8000"), Decimal("0"), Decimal("140"), 0, 0)


class UlezTests(TestCase):
    def test_compliance(self):
        self.assertTrue(ulez_compliant("petrol", date(2006, 1, 1)))
        self.assertFalse(ulez_compliant("petrol", date(2005, 12, 31)))
        self.assertFalse(ulez_compliant("diesel", date(2014, 1, 1)))
        self.assertTrue(ulez_compliant("electric", date(2001, 1, 1)))


class MotTests(TestCase):
    def test_first_mot_in_year_car_turns_3(self):
        reg = date(2026, 12, 14)
        self.assertFalse(mot_due(reg, date(2028, 12, 14))) # 3rd birthday is the next day after this year
        self.assertTrue(mot_due(reg, date(2029, 12, 14)))


class RunningCostsTests(TestCase):
    def test_two_years_used_petrol(self):
        result = running_costs(make_car(), make_usage(), 2, Decimal("3000"))
        year_one = result["yearly_results"][0]
        self.assertEqual(year_one["amounts"]["vehicle_tax"], Decimal("200"))
        self.assertEqual(year_one["amounts"]["mot"], Decimal("54.85"))
        self.assertEqual(len(result["yearly_results"]), 2)
        self.assertTrue(year_one["within_budget"])

    def test_ulez_charged_for_old_diesel(self):
        result = running_costs(make_car("diesel", date(2012, 3, 1)), make_usage(ulez_days = Decimal("10")), 1, Decimal("0"))
        self.assertEqual(result["yearly_results"][0]["amounts"]["ulez"], Decimal("125"))

    def test_electric_congestion_discount(self):
        result = running_costs(make_car("electric"), make_usage(congestion_days = Decimal("10")), 1, Decimal("0"))
        self.assertEqual(result["yearly_results"][0]["amounts"]["congestion"], Decimal("135"))

    def test_invalid_years(self):
        with self.assertRaises(ValueError):
            running_costs(make_car(), make_usage(), 0, Decimal("0"))


class RunningViewTests(TestCase):
    def test_error_years_not_number(self):
        response = self.client.get("/api/running-table/", {
            "make": "Ford", "model": "Fiesta", "price": "9000", "condition": "used",
            "registration_date": "2019-05-01", "fuel_type": "petrol", "annual_miles": "8000",
            "mpg": "50", "fuel_price": "140", "insurance": "600", "years": "two", "annual_budget": "2000",
            })
        self.assertEqual(response.status_code, 400)
        self.assertIn("whole number", response.json()["error"])
