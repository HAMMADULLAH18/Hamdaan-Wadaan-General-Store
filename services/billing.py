
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP


class Sale:
    def __init__(self, sale_id, items, total):
        self.sale_id = sale_id
        self.items = items
        self.total = total
        self.date = datetime.now()

    def generate_receipt(self):
        print("\n" + "=" * 55)
        print("                 APNA GENERAL STORE")
        print("                  PESHAWAR")
        print("=" * 55)

        print(f"Receipt No: {self.sale_id}")
        print(f"Date: {self.date.strftime('%d-%m-%Y %I:%M %p')}")

        print("-" * 55)
        print(
            f"{'Product':<17} {'Qty':<9} "
            f"{'Price':<11} {'Total':<12}"
        )
        print("-" * 55)

        for item in self.items:
            print(
                f"{item['name']:<17} "
                f"{str(item['quantity']):<9} "
                f"{str(item['price']):<11} "
                f"{str(item['line_total']):<12}"
            )

        print("-" * 55)
        print(f"GRAND TOTAL: PKR {self.total}")
        print("=" * 55)
        print("          Thank you for shopping!")
        print("=" * 55)


class BillingSystem:
    def __init__(self, inventory, database):
        self.inventory = inventory
        self.database = database

    def checkout(self, cart):
        if cart.is_empty():
            raise ValueError("Your cart is empty.")

        cart_items = cart.get_items()
        sale_items = []

        total = Decimal("0")

        # Prepare and validate receipt details.
        for item in cart_items:
            product = item["product"]
            quantity = item["quantity"]

            current_product = self.inventory.get_product(
                product.product_id
            )

            if current_product is None:
                raise ValueError(
                    f"{product.name} is no longer available."
                )

            if quantity > current_product.quantity:
                raise ValueError(
                    f"Insufficient stock for {product.name}."
                )

            line_total = (
                product.price * quantity
            ).quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP
            )

            sale_items.append({
                "product_id": product.product_id,
                "name": product.name,
                "quantity": quantity,
                "unit": product.unit,
                "price": product.price,
                "line_total": line_total
            })

            total += line_total

        total = total.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

        # Save sale and update database stock in one transaction.
        sale_id = self.database.save_sale(sale_items)

        # Update in-memory stock only after database success.
        for item in cart_items:
            product = item["product"]
            product.decrease_stock(item["quantity"])

        sale = Sale(sale_id, sale_items, total)

        cart.clear_cart()

        return sale

    def display_sales_history(self):
        history = self.database.get_sales_history()

        if not history:
            print("\nNo sales recorded yet.")
            return

        print("\n========== SALES HISTORY ==========")

        for sale in history:
            total = (
                Decimal(sale["total_paisa"]) / Decimal("100")
            )

            print(
                f"S{sale['sale_id']:04d} | "
                f"{sale['sale_date']} | "
                f"PKR {total:.2f}"
            )

        print("===================================")
