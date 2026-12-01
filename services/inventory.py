from decimal import Decimal
from models.product import Product


class Inventory:
    def __init__(self, database):
        self.database = database
        self.products = {}

        # Load previously saved products from SQLite.
        self.load_products()

    def load_products(self):
        rows = self.database.get_all_products()

        for row in rows:
            product = Product(
                product_id=row["product_id"],
                name=row["name"],
                category=row["category"],
                unit=row["unit"],
                price=Decimal(row["price_paisa"]) / Decimal("100"),
                quantity=row["quantity"],
                low_stock_threshold=row["low_stock_threshold"]
            )

            self.products[product.product_id] = product

    def add_product(self, product):
        if product.product_id in self.products:
            raise ValueError("Product ID already exists.")

        # Save to database first.
        self.database.add_product(product)

        # Then update application memory.
        self.products[product.product_id] = product

    def get_product(self, product_id):
        return self.products.get(str(product_id).strip())

    def search_product(self, keyword):
        keyword = keyword.lower().strip()

        return [
            product
            for product in self.products.values()
            if keyword in product.name.lower()
            or keyword in product.category.lower()
            or keyword in product.product_id.lower()
        ]

    def get_all_products(self):
        return list(self.products.values())

    def restock_product(self, product_id, amount):
        product = self.get_product(product_id)

        if product is None:
            raise ValueError("Product not found.")

        old_quantity = product.quantity

        product.increase_stock(amount)

        try:
            self.database.update_product(product)
        except Exception:
            # Restore memory if database update fails.
            product.quantity = old_quantity
            raise

    def delete_product(self, product_id):
        product_id = str(product_id).strip()

        if product_id not in self.products:
            raise ValueError("Product not found.")

        self.database.delete_product(product_id)

        del self.products[product_id]

    def get_low_stock_products(self):
        return [
            product
            for product in self.products.values()
            if product.is_low_stock()
        ]

    def display_products(self):
        products = self.get_all_products()

        if not products:
            print("\nNo products available.")
            return

        print("\n" + "=" * 75)
        print("                  INVENTORY")
        print("=" * 75)

        print(
            f"{'ID':<8} {'Name':<20} {'Price':<14} "
            f"{'Quantity':<14} {'Unit':<10}"
        )

        print("-" * 75)

        for product in products:
            print(
                f"{product.product_id:<8} "
                f"{product.name:<20} "
                f"PKR {product.price:<10} "
                f"{str(product.quantity):<14} "
                f"{product.unit:<10}"
            )

        print("=" * 75)
