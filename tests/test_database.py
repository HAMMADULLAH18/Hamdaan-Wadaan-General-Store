
import unittest
import tempfile

from pathlib import Path
from decimal import Decimal

from database.db_manager import DatabaseManager
from models.product import Product


class TestDatabaseManager(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()

        db_path = Path(self.temp_directory.name) / "test_shop.db"

        self.db = DatabaseManager(db_path)

        self.product = Product(
            "P001",
            "Sugar",
            "Grocery",
            "kg",
            "180.50",
            "25",
            "5"
        )

        self.db.add_product(self.product)

    def tearDown(self):
        self.db.close()
        self.temp_directory.cleanup()

    def test_add_and_retrieve_product(self):
        product = self.db.get_product("P001")

        self.assertIsNotNone(product)
        self.assertEqual(product["name"], "Sugar")
        self.assertEqual(product["price_paisa"], 18050)
        self.assertEqual(Decimal(product["quantity"]), Decimal("25"))

    def test_save_sale_and_update_stock(self):
        sale_items = [
            {
                "product_id": "P001",
                "name": "Sugar",
                "unit": "kg",
                "quantity": Decimal("2"),
                "price": Decimal("180.50"),
                "line_total": Decimal("361.00")
            }
        ]

        sale_id = self.db.save_sale(sale_items)

        product = self.db.get_product("P001")
        history = self.db.get_sales_history()

        self.assertEqual(sale_id, "S0001")
        self.assertEqual(Decimal(product["quantity"]), Decimal("23"))
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["total_paisa"], 36100)

    def test_failed_sale_does_not_change_stock(self):
        sale_items = [
            {
                "product_id": "P001",
                "name": "Sugar",
                "unit": "kg",
                "quantity": Decimal("30"),
                "price": Decimal("180.50"),
                "line_total": Decimal("5415.00")
            }
        ]

        with self.assertRaises(ValueError):
            self.db.save_sale(sale_items)

        product = self.db.get_product("P001")
        history = self.db.get_sales_history()

        self.assertEqual(Decimal(product["quantity"]), Decimal("25"))
        self.assertEqual(len(history), 0)


if __name__ == "__main__":
    unittest.main()
