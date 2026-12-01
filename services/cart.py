from decimal import Decimal, ROUND_HALF_UP


class Cart:
    def __init__(self):
        self.items = {}

    def add_item(self, product, quantity):
        quantity = Decimal(str(quantity))

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        existing_quantity = self.items.get(
            product.product_id,
            {}
        ).get("quantity", Decimal("0"))

        total_quantity = existing_quantity + quantity

        if total_quantity > product.quantity:
            raise ValueError(
                f"Only {product.quantity} {product.unit} "
                f"available for {product.name}."
            )

        self.items[product.product_id] = {
            "product": product,
            "quantity": total_quantity
        }

    def remove_item(self, product_id):
        if product_id not in self.items:
            raise ValueError("Product not found in cart.")

        del self.items[product_id]

    def get_items(self):
        return list(self.items.values())

    def calculate_total(self):
        total = Decimal("0")

        for item in self.items.values():
            product = item["product"]
            quantity = item["quantity"]

            total += product.price * quantity

        return total.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

    def clear_cart(self):
        self.items.clear()

    def is_empty(self):
        return len(self.items) == 0
