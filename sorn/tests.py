from django.test import TestCase
from decimal import Decimal
from .costs import sorn_savings


class SornSavingsTests(TestCase):
    def test_savings(self):
        result = sorn_savings(Decimal("240"), Decimal("600"), 5, 6)
        self.assertEqual(result["sorn_fee"]["value"], Decimal("0"))
        self.assertEqual(result["refund"]["value"], Decimal("100")) # 5 x £20
        self.assertEqual(result["total_saved"], Decimal("420")) # 6 x £20 tax + 6 x £50 insurance

    def test_too_many_months_left(self):
        with self.assertRaises(ValueError):
            sorn_savings(Decimal("200"), Decimal("0"), 12, 6)


class SornViewTests(TestCase):
    def test_full(self):
        response = self.client.get("/api/sorn-table/", {"annual_tax": "200", "months_off_road": "3"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Decimal(response.json()["total_saved"]), Decimal("50"))

    def test_error_missing_tax(self):
        response = self.client.get("/api/sorn-table/", {"months_off_road": "3"})
        self.assertEqual(response.status_code, 400)
