
from models.product import Product
from services.inventory import Inventory
from services.cart import Cart
from services.billing import BillingSystem
from database.db_manager import DatabaseManager


def add_sample_products(inventory):

    # Add sample products only when the database is empty.
    if inventory.get_all_products():
        return

    sample_products = [
        Product("P001", "Sugar", "Grocery", "kg", "180.50", "25", "5"),
        Product("P002", "Rice", "Grocery", "kg", "320.00", "40", "5"),
        Product("P003", "Cooking Oil", "Grocery", "litre", "550.00", "20", "4"),
        Product("P004", "Milk", "Dairy", "litre", "220.00", "15", "3"),
        Product("P005", "Biscuits", "Snacks", "pack", "80.00", "3", "5")
        
    ]

    for product in sample_products:
        inventory.add_product(product)


def main():

    database = DatabaseManager()

    try:
        inventory = Inventory(database)
        billing = BillingSystem(inventory, database)

        add_sample_products(inventory)

        print("\nWelcome to Hamdaan & Wadaan Brother's General Store!")
        print("Inventory and Billing Management System")

        while True:
            print("\n========== MAIN MENU ==========")
            print("1. Display All Products")
            print("2. Search Product")
            print("3. Add New Product")
            print("4. Restock Product")
            print("5. Create Customer Bill")
            print("6. View Low Stock Products")
            print("7. View Sales History")
            print("8. Delete Product")
            print("0. Exit")
            print("===============================")

            choice = input("Enter your choice: ").strip()

            try:

                if choice == "1":
                    inventory.display_products()

                elif choice == "2":
                    keyword = input(
                        "Enter product name or ID: "
                    )

                    results = inventory.search_product(keyword)

                    if results:
                        for product in results:
                            print(product)
                    else:
                        print("No matching products found.")

                elif choice == "3":
                    product_id = input("Product ID: ")
                    name = input("Product name: ")
                    category = input("Category: ")
                    unit = input(
                        "Unit (piece/kg/litre/pack): "
                    )
                    price = input("Price in PKR: ")
                    quantity = input("Initial quantity: ")
                    threshold = input("Low-stock threshold: ")

                    product = Product(
                        product_id,
                        name,
                        category,
                        unit,
                        price,
                        quantity,
                        threshold
                    )

                    inventory.add_product(product)

                    print("Product added successfully!")

                elif choice == "4":
                    product_id = input("Enter product ID: ")
                    amount = input("Enter quantity to add: ")

                    inventory.restock_product(
                        product_id,
                        amount
                    )

                    print("Stock updated successfully!")

                elif choice == "5":
                    cart = Cart()

                    while True:
                        inventory.display_products()

                        product_id = input(
                            "\nEnter product ID "
                            "(or 'done' to checkout): "
                        ).strip()

                        if product_id.lower() == "done":
                            break

                        product = inventory.get_product(product_id)

                        if product is None:
                            print("Product not found.")
                            continue

                        quantity = input(
                            f"Enter quantity of {product.name}: "
                        )

                        cart.add_item(product, quantity)

                        print("Product added to cart!")

                    if not cart.is_empty():

                        print(
                            f"\nCart Total: "
                            f"PKR {cart.calculate_total():.2f}"
                        )

                        confirm = input(
                            "Complete this sale? (yes/no): "
                        ).strip().lower()

                        if confirm == "yes":
                            sale = billing.checkout(cart)

                            sale.generate_receipt()

                            print("Sale completed successfully!")

                        else:
                            print("Sale cancelled.")

                    else:
                        print("Cart is empty.")

                elif choice == "6":
                    low_stock = inventory.get_low_stock_products()

                    print("\n========== LOW STOCK ALERT ==========")

                    if low_stock:
                        for product in low_stock:
                            print(
                                f"{product.name}: "
                                f"{product.quantity} "
                                f"{product.unit} remaining"
                            )
                    else:
                        print(
                            "All products have sufficient stock."
                        )

                elif choice == "7":
                    billing.display_sales_history()

                elif choice == "8":
                    product_id = input(
                        "Enter product ID to delete: "
                    )

                    inventory.delete_product(product_id)

                    print("Product deleted successfully!")

                elif choice == "0":
                    print("\nThank you for using our system!")
                    break

                else:
                    print("Invalid choice. Please try again.")

            except (ValueError, ArithmeticError) as error:
                print(f"\nError: {error}")

            except Exception as error:
                print(f"\nUnexpected error: {error}")

    finally:
        database.close()


if __name__ == "__main__":
    main()
