from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


class Product:
    def __init__(
        self,
        product_id,
        name,
        category,
        unit,
        price,
        quantity,
        low_stock_threshold=5
    ):
        self.product_id = str(product_id).strip()
        self.name = str(name).strip()
        self.category = str(category).strip()
        self.unit = str(unit).strip().lower()

        if not self.product_id:
            raise ValueError("Product ID cannot be empty.")

        if not self.name:
            raise ValueError("Product name cannot be empty.")

        if self.unit not in ["piece", "kg", "litre", "pack"]:
            raise ValueError("Invalid product unit.")

        try:
            self.price = Decimal(str(price)).quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP
            )
            self.quantity = Decimal(str(quantity))
            self.low_stock_threshold = Decimal(
                str(low_stock_threshold)
            )
        except (InvalidOperation, ValueError):
            raise ValueError("Enter valid numeric values.")

        if self.price <= 0:
            raise ValueError("Price must be greater than zero.")

        if self.quantity < 0:
            raise ValueError("Stock cannot be negative.")

        if self.low_stock_threshold < 0:
            raise ValueError("Low-stock threshold cannot be negative.")

    def increase_stock(self, amount):
        amount = Decimal(str(amount))

        if amount <= 0:
            raise ValueError("Stock addition must be positive.")

        self.quantity += amount

    def decrease_stock(self, amount):
        amount = Decimal(str(amount))

        if amount <= 0:
            raise ValueError("Sale quantity must be positive.")

        if amount > self.quantity:
            raise ValueError("Insufficient stock.")

        self.quantity -= amount

    def is_low_stock(self):
        return self.quantity <= self.low_stock_threshold

    def __str__(self):
        return (
            f"{self.product_id} | {self.name} | "
            f"PKR {self.price} | "
            f"{self.quantity} {self.unit}"
        )
