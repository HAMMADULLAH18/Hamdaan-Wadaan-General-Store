
import streamlit as st
from decimal import Decimal

from database.db_manager import DatabaseManager
from models.product import Product
from services.inventory import Inventory
from services.cart import Cart
from services.billing import BillingSystem
from utils.receipt_generator import generate_receipt_pdf


st.set_page_config(
    page_title="Hamdaan & Wadaan General Store",
    page_icon="🛒",
    layout="wide"
)

st.markdown("""
<style>
.stApp { background-color: #F5F7FA; }
h1, h2, h3 { color: #172B4D; }

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E8EDF3;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 3px 12px rgba(15,23,42,.035);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #172B4D !important;
    font-weight: 700;
}

.stButton button, .stFormSubmitButton button {
    border-radius: 8px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


database = DatabaseManager()

try:
    inventory = Inventory(database)
    billing = BillingSystem(inventory, database)

    products = database.get_all_products()
    sales = database.get_sales_history()

    if "cart_items" not in st.session_state:
        st.session_state.cart_items = {}

    st.sidebar.title("🛒 Hamdaan & Wadaan")
    st.sidebar.caption("General Store Management System")

    page = st.sidebar.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Products",
            "Inventory",
            "Create Bill",
            "Sales History",
            "Reports"
        ]
    )

    st.sidebar.divider()
    st.sidebar.caption("DESIGNED & DEVELOPED BY")
    st.sidebar.markdown("## MMaddii")
    st.sidebar.caption("Application Developer")

    # ================================================
    # DASHBOARD
    # ================================================
    if page == "Dashboard":
        st.title("Dashboard")
        st.caption("Overview of your general store")

        low_stock = [
            p for p in products
            if Decimal(p["quantity"]) <= Decimal(p["low_stock_threshold"])
        ]

        revenue = sum(int(s["total_paisa"]) for s in sales) / 100

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Products", len(products))
        c2.metric("Low Stock Items", len(low_stock))
        c3.metric("Total Sales", len(sales))
        c4.metric("Total Revenue", f"PKR {revenue:,.2f}")

        st.subheader("Low Stock Alerts")

        if low_stock:
            st.dataframe([
                {
                    "Product ID": p["product_id"],
                    "Product": p["name"],
                    "Available": p["quantity"],
                    "Unit": p["unit"],
                    "Threshold": p["low_stock_threshold"]
                }
                for p in low_stock
            ], use_container_width=True, hide_index=True)
        else:
            st.success("All products have sufficient stock.")

        st.subheader("Recent Sales")

        if sales:
            st.dataframe(sales[:5], use_container_width=True)
        else:
            st.info("No sales recorded yet.")

    # ================================================
    # PRODUCTS
    # ================================================
    elif page == "Products":
        st.title("Product Management")

        with st.expander("➕ Add New Product"):
            with st.form("add_product_form"):
                c1, c2 = st.columns(2)

                product_id = c1.text_input("Product ID").strip().upper()
                name = c2.text_input("Product Name")
                category = c1.text_input("Category")

                unit = c2.selectbox(
                    "Unit",
                    ["piece", "kg", "litre", "pack"]
                )

                price = c1.number_input(
                    "Price (PKR)",
                    min_value=0.01,
                    value=100.0
                )

                quantity = c2.number_input(
                    "Initial Quantity",
                    min_value=0.0,
                    value=10.0
                )

                threshold = c1.number_input(
                    "Low Stock Threshold",
                    min_value=0.0,
                    value=5.0
                )

                submitted = st.form_submit_button(
                    "Save Product",
                    use_container_width=True
                )

                if submitted:
                    try:
                        product = Product(
                            product_id,
                            name,
                            category,
                            unit,
                            Decimal(str(price)),
                            Decimal(str(quantity)),
                            Decimal(str(threshold))
                        )

                        inventory.add_product(product)
                        st.success("Product added successfully!")
                        st.rerun()

                    except Exception as e:
                        st.error(str(e))

        st.subheader("Search Products")
        search = st.text_input("Search by ID or name")

        filtered = products

        if search:
            filtered = [
                p for p in products
                if search.lower() in p["product_id"].lower()
                or search.lower() in p["name"].lower()
            ]

        if filtered:
            st.dataframe([
                {
                    "ID": p["product_id"],
                    "Name": p["name"],
                    "Category": p["category"],
                    "Unit": p["unit"],
                    "Price (PKR)": f'{int(p["price_paisa"]) / 100:.2f}',
                    "Quantity": p["quantity"],
                    "Threshold": p["low_stock_threshold"]
                }
                for p in filtered
            ], use_container_width=True, hide_index=True)
        else:
            st.info("No matching products.")

        st.subheader("Delete Product")

        if products:
            delete_id = st.selectbox(
                "Select product to delete",
                [p["product_id"] for p in products]
            )

            confirm = st.checkbox("Confirm product deletion")

            if st.button("Delete Selected Product"):
                if confirm:
                    try:
                        inventory.delete_product(delete_id)
                        st.success("Product deleted.")
                        st.rerun()
                    except Exception as e:
                        st.error(str(e))
                else:
                    st.warning("Please confirm before deleting.")

    # ================================================
    # INVENTORY
    # ================================================
    elif page == "Inventory":
        st.title("Inventory Management")

        products = database.get_all_products()

        low_stock = [
            p for p in products
            if Decimal(p["quantity"]) <= Decimal(p["low_stock_threshold"])
        ]

        stock_value = sum(
            (Decimal(p["price_paisa"]) / 100) * Decimal(p["quantity"])
            for p in products
        )

        c1, c2, c3 = st.columns(3)
        c1.metric("Total Products", len(products))
        c2.metric("Low Stock Items", len(low_stock))
        c3.metric("Estimated Stock Value", f"PKR {stock_value:,.2f}")

        st.subheader("Current Stock")

        if products:
            st.dataframe([
                {
                    "Product ID": p["product_id"],
                    "Product": p["name"],
                    "Quantity": p["quantity"],
                    "Unit": p["unit"],
                    "Threshold": p["low_stock_threshold"],
                    "Status": (
                        "Low Stock"
                        if Decimal(p["quantity"]) <= Decimal(p["low_stock_threshold"])
                        else "In Stock"
                    )
                }
                for p in products
            ], use_container_width=True, hide_index=True)

        st.divider()
        st.subheader("Restock Product")

        if products:
            with st.form("restock_form"):
                selected_id = st.selectbox(
                    "Select Product",
                    [p["product_id"] for p in products],
                    format_func=lambda pid: next(
                        p["name"] for p in products
                        if p["product_id"] == pid
                    )
                )

                amount = st.number_input(
                    "Quantity to Add",
                    min_value=0.01,
                    value=1.0
                )

                submitted = st.form_submit_button("Update Stock")

                if submitted:
                    try:
                        inventory.restock_product(selected_id, str(amount))
                        st.success("Stock updated successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(str(e))
        else:
            st.info("No products available.")

    # ================================================
    # CUSTOMER BILLING
    # ================================================
    elif page == "Create Bill":
        st.title("Customer Billing")
        st.caption("Create bills and complete customer sales")

        products = database.get_all_products()

        if not products:
            st.warning("Please add products first.")
        else:
            st.subheader("Add Products to Cart")

            with st.form("add_to_cart_form"):
                selected_id = st.selectbox(
                    "Select Product",
                    [p["product_id"] for p in products],
                    format_func=lambda pid: next(
                        f'{p["name"]} — PKR {int(p["price_paisa"]) / 100:.2f} per {p["unit"]}'
                        for p in products if p["product_id"] == pid
                    )
                )

                selected_product = inventory.get_product(selected_id)

                quantity = st.number_input(
                    f"Quantity ({selected_product.unit})",
                    min_value=0.01,
                    value=1.0,
                    step=0.5
                )

                add_submit = st.form_submit_button("Add to Cart")

                if add_submit:
                    try:
                        new_quantity = (
                            Decimal(str(st.session_state.cart_items.get(selected_id, "0")))
                            + Decimal(str(quantity))
                        )

                        if new_quantity > selected_product.quantity:
                            st.error(
                                f"Insufficient stock. Available: {selected_product.quantity}"
                            )
                        else:
                            st.session_state.cart_items[selected_id] = str(new_quantity)
                            st.success("Product added to cart!")
                            st.rerun()

                    except Exception as e:
                        st.error(str(e))

            st.divider()
            st.subheader("Customer Cart")

            cart_rows = []
            cart_total = Decimal("0.00")

            for product_id, cart_quantity in st.session_state.cart_items.items():
                product = inventory.get_product(product_id)

                if product is None:
                    continue

                qty = Decimal(str(cart_quantity))
                line_total = product.price * qty
                cart_total += line_total

                cart_rows.append({
                    "Product": product.name,
                    "Quantity": f"{qty} {product.unit}",
                    "Unit Price": f"PKR {product.price:.2f}",
                    "Subtotal": f"PKR {line_total:.2f}"
                })

            if cart_rows:
                st.dataframe(
                    cart_rows,
                    use_container_width=True,
                    hide_index=True
                )

                st.markdown(f"### Total Amount: PKR {cart_total:,.2f}")

                remove_id = st.selectbox(
                    "Remove an item",
                    list(st.session_state.cart_items.keys()),
                    format_func=lambda pid: inventory.get_product(pid).name
                )

                c1, c2 = st.columns(2)

                if c1.button("Remove Selected Item"):
                    del st.session_state.cart_items[remove_id]
                    st.rerun()

                if c2.button("Clear Cart"):
                    st.session_state.cart_items = {}
                    st.rerun()

                st.divider()

                if st.button(
                    "Complete Sale & Generate Receipt",
                    type="primary",
                    use_container_width=True
                ):
                    try:
                        cart = Cart()

                        for product_id, cart_quantity in st.session_state.cart_items.items():
                            product = inventory.get_product(product_id)
                            cart.add_item(product, Decimal(str(cart_quantity)))

                        completed_sale = billing.checkout(cart)

                        sale_id = getattr(
                            completed_sale,
                            "sale_id",
                            "Completed"
                        )

                        st.session_state.last_receipt = {
                            "sale_id": str(sale_id),
                            "items": cart_rows,
                            "total": str(cart_total)
                        }

                        st.session_state.cart_items = {}
                        st.success("Sale completed successfully!")
                        st.rerun()

                    except Exception as e:
                        st.error(f"Could not complete sale: {e}")

            else:
                st.info("Your cart is empty.")

            # Latest receipt PDF
            if st.session_state.get("last_receipt"):
                st.divider()
                st.subheader("Latest Receipt")

                receipt = st.session_state.last_receipt

                st.markdown("**Hamdaan & Wadaan Brother's General Store**")
                st.caption(f"Sale ID: {receipt['sale_id']}")

                st.dataframe(
                    receipt["items"],
                    use_container_width=True,
                    hide_index=True
                )

                st.markdown(f"### Total Paid: PKR {Decimal(receipt['total']):,.2f}")

                pdf_data = generate_receipt_pdf(
                    receipt["sale_id"],
                    receipt["items"],
                    Decimal(receipt["total"])
                )

                st.download_button(
                    "📄 Download PDF Receipt",
                    data=pdf_data,
                    file_name=f"Receipt_{receipt['sale_id']}.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

                st.success("Thank you for shopping with us!")

    # ================================================
    # SALES HISTORY + OLD RECEIPT PDF
    # ================================================
    elif page == "Sales History":
        st.title("Sales History")

        sales = database.get_sales_history()

        if sales:
            st.dataframe(sales, use_container_width=True)

            selected_sale = st.selectbox(
                "Select a Sale ID",
                [s["sale_id"] for s in sales]
            )

            sale_items = database.get_sale_items(selected_sale)

            if sale_items:
                st.subheader(f"Items in Sale {selected_sale}")

                st.dataframe(
                    sale_items,
                    use_container_width=True,
                    hide_index=True
                )

                receipt_items = []

                for item in sale_items:
                    quantity = Decimal(str(item["quantity"]))
                    unit_price = Decimal(str(item["unit_price_paisa"])) / 100
                    subtotal = Decimal(str(item["line_total_paisa"])) / 100

                    receipt_items.append({
                        "Product": item["product_name"],
                        "Quantity": f"{quantity} {item['unit']}",
                        "Unit Price": f"PKR {unit_price:.2f}",
                        "Subtotal": f"PKR {subtotal:.2f}"
                    })

                selected_record = next(
                    sale for sale in sales
                    if sale["sale_id"] == selected_sale
                )

                old_pdf = generate_receipt_pdf(
                    selected_sale,
                    receipt_items,
                    Decimal(str(selected_record["total_paisa"])) / 100,
                    receipt_date=selected_record["sale_date"]
                )

                st.download_button(
                    "📄 Download This Sale's Receipt",
                    data=old_pdf,
                    file_name=f"Receipt_{selected_sale}.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
        else:
            st.info("No sales have been recorded yet.")

    # ================================================
    # REPORTS
    # ================================================
    elif page == "Reports":
        st.title("Store Reports")

        products = database.get_all_products()
        sales = database.get_sales_history()

        revenue = sum(int(s["total_paisa"]) for s in sales) / 100

        stock_units = sum(
            Decimal(p["quantity"]) for p in products
        )

        c1, c2, c3 = st.columns(3)
        c1.metric("Total Revenue", f"PKR {revenue:,.2f}")
        c2.metric("Completed Transactions", len(sales))
        c3.metric("Total Stock Quantity", f"{stock_units:,.2f}")

        st.subheader("Product Stock Summary")

        if products:
            st.dataframe([
                {
                    "Product": p["name"],
                    "Quantity": p["quantity"],
                    "Unit": p["unit"],
                    "Price (PKR)": f'{int(p["price_paisa"]) / 100:.2f}'
                }
                for p in products
            ], use_container_width=True, hide_index=True)

        st.subheader("Transaction Summary")

        if sales:
            st.dataframe(sales, use_container_width=True)
        else:
            st.info("No transaction data available.")

    # ================================================
    # FOOTER
    # ================================================
    st.divider()

    footer_col1, footer_col2, footer_col3 = st.columns([1, 2, 1])

    with footer_col2:
        st.markdown(
            "<p style='text-align:center; color:#64748B;'>Designed & Developed with ❤️ by</p>",
            unsafe_allow_html=True
        )
        st.markdown(
            "<h2 style='text-align:center; color:#0F766E;'>MMaddii</h2>",
            unsafe_allow_html=True
        )
        st.markdown(
            "<p style='text-align:center; color:#64748B; font-size:13px;'>Hamdaan & Wadaan Brother's General Store<br>© 2026</p>",
            unsafe_allow_html=True
        )

finally:
    database.close()
