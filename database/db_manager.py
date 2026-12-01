
import sqlite3
from pathlib import Path
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP


class DatabaseManager:

    def __init__(self, db_path="database/shop.db"):
        self.db_path = Path(db_path)

        # Create the database folder if it doesn't exist.
        self.db_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.connection = sqlite3.connect(
            str(self.db_path)
        )

        self.connection.row_factory = sqlite3.Row

        self.connection.execute("PRAGMA foreign_keys = ON")

        self.create_tables()

    @staticmethod
    def money_to_paisa(amount):
        amount = Decimal(str(amount)).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

        return int(amount * 100)

    @staticmethod
    def paisa_to_money(paisa):
        return Decimal(paisa) / Decimal("100")

    def create_tables(self):
        cursor = self.connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                unit TEXT NOT NULL,
                price_paisa INTEGER NOT NULL,
                quantity TEXT NOT NULL,
                low_stock_threshold TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
                sale_date TEXT NOT NULL,
                total_paisa INTEGER NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sale_items (
                item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                sale_id INTEGER NOT NULL,
                product_id TEXT NOT NULL,
                product_name TEXT NOT NULL,
                unit TEXT NOT NULL,
                quantity TEXT NOT NULL,
                unit_price_paisa INTEGER NOT NULL,
                line_total_paisa INTEGER NOT NULL,

                FOREIGN KEY (sale_id)
                REFERENCES sales(sale_id)
            )
        """)

        self.connection.commit()

    def add_product(self, product):
        query = """
            INSERT INTO products (
                product_id,
                name,
                category,
                unit,
                price_paisa,
                quantity,
                low_stock_threshold
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        values = (
            product.product_id,
            product.name,
            product.category,
            product.unit,
            self.money_to_paisa(product.price),
            str(product.quantity),
            str(product.low_stock_threshold)
        )

        with self.connection:
            self.connection.execute(query, values)

    def get_product(self, product_id):
        cursor = self.connection.execute(
            "SELECT * FROM products WHERE product_id = ?",
            (str(product_id).strip(),)
        )

        return cursor.fetchone()

    def get_all_products(self):
        cursor = self.connection.execute(
            "SELECT * FROM products ORDER BY name"
        )

        return cursor.fetchall()

    def update_product(self, product):
        query = """
            UPDATE products
            SET name = ?,
                category = ?,
                unit = ?,
                price_paisa = ?,
                quantity = ?,
                low_stock_threshold = ?
            WHERE product_id = ?
        """

        values = (
            product.name,
            product.category,
            product.unit,
            self.money_to_paisa(product.price),
            str(product.quantity),
            str(product.low_stock_threshold),
            product.product_id
        )

        with self.connection:
            cursor = self.connection.execute(query, values)

            if cursor.rowcount == 0:
                raise ValueError("Product not found.")

    def delete_product(self, product_id):
        with self.connection:
            cursor = self.connection.execute(
                "DELETE FROM products WHERE product_id = ?",
                (str(product_id).strip(),)
            )

            if cursor.rowcount == 0:
                raise ValueError("Product not found.")

    def save_sale(self, items):
        if not items:
            raise ValueError("Cannot save an empty sale.")

        total_paisa = sum(
            self.money_to_paisa(item["line_total"])
            for item in items
        )

        # BEGIN IMMEDIATE reserves the write transaction.
        # All stock changes and sale records succeed together,
        # or they are rolled back together.
        try:
            with self.connection:
                self.connection.execute("BEGIN IMMEDIATE")

                # Validate every product before changing stock.
                for item in items:
                    cursor = self.connection.execute(
                        "SELECT quantity FROM products "
                        "WHERE product_id = ?",
                        (item["product_id"],)
                    )

                    row = cursor.fetchone()

                    if row is None:
                        raise ValueError(
                            f"{item['name']} is not in the database."
                        )

                    available = Decimal(row["quantity"])
                    requested = Decimal(str(item["quantity"]))

                    if requested <= 0:
                        raise ValueError(
                            "Sale quantity must be positive."
                        )

                    if requested > available:
                        raise ValueError(
                            f"Insufficient stock for {item['name']}."
                        )

                # Create the main sale record.
                cursor = self.connection.execute(
                    """
                    INSERT INTO sales (sale_date, total_paisa)
                    VALUES (?, ?)
                    """,
                    (
                        datetime.now().isoformat(timespec="seconds"),
                        total_paisa
                    )
                )

                sale_id = cursor.lastrowid

                # Save sale items and reduce stock.
                for item in items:
                    product_id = item["product_id"]
                    quantity = Decimal(str(item["quantity"]))

                    row = self.connection.execute(
                        "SELECT quantity FROM products "
                        "WHERE product_id = ?",
                        (product_id,)
                    ).fetchone()

                    remaining = Decimal(row["quantity"]) - quantity

                    self.connection.execute(
                        """
                        UPDATE products
                        SET quantity = ?
                        WHERE product_id = ?
                        """,
                        (str(remaining), product_id)
                    )

                    self.connection.execute(
                        """
                        INSERT INTO sale_items (
                            sale_id,
                            product_id,
                            product_name,
                            unit,
                            quantity,
                            unit_price_paisa,
                            line_total_paisa
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            sale_id,
                            product_id,
                            item["name"],
                            item["unit"],
                            str(quantity),
                            self.money_to_paisa(item["price"]),
                            self.money_to_paisa(item["line_total"])
                        )
                    )

            return f"S{sale_id:04d}"

        except Exception:
            raise

    def get_sales_history(self):
        cursor = self.connection.execute("""
            SELECT
                sale_id,
                sale_date,
                total_paisa
            FROM sales
            ORDER BY sale_id DESC
        """)

        return cursor.fetchall()

    def get_sale_items(self, sale_id):
        cursor = self.connection.execute(
            """
            SELECT *
            FROM sale_items
            WHERE sale_id = ?
            """,
            (sale_id,)
        )

        return cursor.fetchall()

    def close(self):
        self.connection.close()
