from django.test import TestCase
from decimal import Decimal
from datetime import date
from .tax import first_year_rate, band_2001_to_2017, tax_year_number, vehicle_tax_total, vehicle_tax_lines


class FirstYearRateTests(TestCase):
    def test_bands(self):
        self.assertEqual(first_year_rate(0), Decimal("10"))
        self.assertEqual(first_year_rate(50), Decimal("115"))
        self.assertEqual(first_year_rate(51), Decimal("135"))
        self.assertEqual(first_year_rate(120), Decimal("455"))
        self.assertEqual(first_year_rate(300), Decimal("5690"))


class Bands2001To2017Tests(TestCase):
    def test_band_letters(self):
        self.assertEqual(band_2001_to_2017(100, date(2010, 1, 1)), ("A", Decimal("20")))
        self.assertEqual(band_2001_to_2017(119, date(2010, 1, 1)), ("C", Decimal("35")))
        self.assertEqual(band_2001_to_2017(300, date(2010, 1, 1)), ("M", Decimal("790")))

    def test_band_k_cap_before_23_march_2006(self):
        self.assertEqual(band_2001_to_2017(300, date(2005, 1, 1)), ("K", Decimal("445")))


class TaxYearNumberTests(TestCase):
    def test_tax_year_number(self):
        self.assertEqual(tax_year_number(date(2025, 6, 1), date(2026, 5, 31)), 1)
        self.assertEqual(tax_year_number(date(2025, 6, 1), date(2026, 6, 1)), 2)


class VehicleTaxTotalTests(TestCase):
    def test_new_petrol_car_pays_first_year_rate(self):
        today = date(2026, 12, 14)
        self.assertEqual(vehicle_tax_total("petrol", today, 120, 1500, Decimal("25000"), today), Decimal("455"))

    def test_used_cheap_car_pays_standard_rate(self):
        self.assertEqual(
            vehicle_tax_total("petrol", date(2019, 5, 1), 110, 1000, Decimal("15000"), date(2026, 12, 14)),
            Decimal("200"),
            )

    def test_expensive_car_supplement_years_2_to_6(self):
        reg = date(2024, 1, 1)
        self.assertEqual(vehicle_tax_total("petrol", reg, 140, 2000, Decimal("45000"), date(2026, 1, 1)), Decimal("640"))
        self.assertEqual(vehicle_tax_total("petrol", reg, 140, 2000, Decimal("45000"), date(2030, 1, 1)), Decimal("200"))

    def test_electric_threshold_50000_from_april_2026(self):
        reg = date(2026, 5, 1)
        on = date(2027, 6, 1)
        self.assertEqual(vehicle_tax_total("electric", reg, 0, 0, Decimal("45000"), on), Decimal("200"))
        self.assertEqual(vehicle_tax_total("electric", reg, 0, 0, Decimal("55000"), on), Decimal("640"))

    def test_pre_2001_engine_size(self):
        on = date(2026, 12, 14)
        self.assertEqual(vehicle_tax_total("petrol", date(1999, 1, 1), 0, 1400, Decimal("0"), on), Decimal("230"))
        self.assertEqual(vehicle_tax_total("petrol", date(1999, 1, 1), 0, 2000, Decimal("0"), on), Decimal("375"))

    def test_historic_vehicle_exempt(self):
        self.assertEqual(
            vehicle_tax_total("petrol", date(1980, 1, 1), 0, 2000, Decimal("0"), date(2026, 12, 14)),
            Decimal("0"),
            )

    def test_invalid_fuel_type(self):
        with self.assertRaises(ValueError):
            vehicle_tax_lines("steam", date(2020, 1, 1), 100, 0, Decimal("0"), date(2026, 1, 1))

    def test_registration_after_purchase(self):
        with self.assertRaises(ValueError):
            vehicle_tax_lines("petrol", date(2027, 1, 1), 100, 0, Decimal("0"), date(2026, 1, 1))
