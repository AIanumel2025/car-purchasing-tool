from django.test import TestCase
from decimal import Decimal
from datetime import date
from .costs import purchase_costs


def make_car(condition = "used", price = "9000"):
    return {
        "make": "Ford",
        "model": "Fiesta",
        "price": Decimal(price),
        "list_price": Decimal(price),
        "condition": condition,
        "registration_date": date(2019, 5, 1),
        "purchase_date": date(2026, 12, 14),
        "fuel_type": "petrol",
        "co2": 110,
        "engine_cc": 1000,
        }

no_fees = {"admin_fee": Decimal("0"), "delivery_fee": Decimal("0"), "buyer_premium_percent": Decimal("0"), "history_check": Decimal("0")}


class PurchaseCostsTests(TestCase):
    def test_private_seller(self):
        result = purchase_costs(make_car(), "private", Decimal("10000"), Decimal("0"), Decimal("0"), Decimal("0"), Decimal("20"))
        self.assertEqual(result["total"], Decimal("9220")) # 9000 + 20 check + 200 tax
        self.assertEqual(result["left_in_budget"], Decimal("780"))
        self.assertTrue(result["within_budget"])
        self.assertEqual(result["highest_price_in_budget"], Decimal("9780"))

    def test_private_seller_ignores_dealer_fee(self):
        result = purchase_costs(make_car(), "private", Decimal("10000"), Decimal("199"), Decimal("0"), Decimal("0"), Decimal("0"))
        self.assertEqual(result["total"], Decimal("9200"))

    def test_new_car_from_dealer(self):
        result = purchase_costs(make_car("new", "20000"), "dealer", Decimal("20000"), Decimal("100"), Decimal("0"), Decimal("0"), Decimal("0"))
        # 20000 + 100 admin + 55 registration + 405 first year tax (110 g/km)
        self.assertEqual(result["total"], Decimal("20560"))
        self.assertFalse(result["within_budget"])
        self.assertEqual(result["inputs"]["registration_date"], "2026-12-14")

    def test_auction_premium(self):
        result = purchase_costs(make_car(price = "5000"), "auction", Decimal("6000"), Decimal("0"), Decimal("0"), Decimal("10"), Decimal("0"))
        self.assertEqual(result["total"], Decimal("5700")) # 5000 + 500 premium + 200 tax
        highest = result["highest_price_in_budget"].quantize(Decimal("0.01"))
        self.assertEqual(highest, Decimal("5272.73")) # (6000 - 200 tax) / 1.10

    def test_new_car_from_private_seller_not_allowed(self):
        with self.assertRaises(ValueError):
            purchase_costs(make_car("new"), "private", Decimal("1"), **no_fees)

    def test_unknown_seller(self):
        with self.assertRaises(ValueError):
            purchase_costs(make_car(), "friend", Decimal("1"), **no_fees)


class PurchaseViewTests(TestCase):
    def test_full(self):
        response = self.client.get("/api/purchase-table/", {
            "make": "Ford", "model": "Fiesta", "price": "9000", "condition": "used",
            "registration_date": "2019-05-01", "purchase_date": "2026-12-14",
            "fuel_type": "petrol", "co2": "110", "seller": "dealer", "budget": "10000", "admin_fee": "99",
            })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Decimal(response.json()["total"]), Decimal("9299"))

    def test_error_missing_price(self):
        response = self.client.get("/api/purchase-table/", {"make": "Ford", "model": "Fiesta"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("price is required", response.json()["error"])

    def test_error_bad_date(self):
        response = self.client.get("/api/purchase-table/", {
            "make": "Ford", "model": "Fiesta", "price": "9000", "condition": "used",
            "registration_date": "May 2019", "fuel_type": "petrol", "seller": "dealer", "budget": "1",
            })
        self.assertEqual(response.status_code, 400)
        self.assertIn("YYYY-MM-DD", response.json()["error"])

    def test_post_not_allowed(self):
        response = self.client.post("/api/purchase-table/")
        self.assertEqual(response.status_code, 405)


class HomeViewTests(TestCase):
    def test_home_page_is_not_an_error(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("/api/purchase-table/", response.json()["endpoints"])
