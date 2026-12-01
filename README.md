# 🛒 Hamdaan & Wadaan Brother's General Store

### Inventory & Billing Management System

<p align="center">
  <strong>A Smart Digital Solution for Small Grocery Businesses</strong>
  <br>
  Built with Python • Streamlit • SQLite • Object-Oriented Programming
</p>

<p align="center">
  <a href="https://hamdaan-wadaan-general-store-3hwfbprh2wenuajtjulzzp.streamlit.app/">
    <strong>🌐 LIVE APPLICATION</strong>
  </a>
  &nbsp; | &nbsp;
  <a href="https://github.com/HAMMADULLAH18/Hamdaan-Wadaan-General-Store">
    <strong>💻 GITHUB REPOSITORY</strong>
  </a>
</p>

---

## 🚀 Project Overview

Managing a grocery store manually can be time-consuming and challenging. Tracking inventory, calculating customer bills, monitoring stock levels, and maintaining sales records requires accuracy and organization.

**Hamdaan & Wadaan Brother's General Store** is a web-based Inventory and Billing Management System developed to simplify these everyday business operations.

The application transforms traditional manual store management into a digital workflow through an intuitive dashboard, automated billing, inventory tracking, PDF receipts, and business reporting.

It demonstrates the practical application of **Python Object-Oriented Programming, database management, and web application development** in solving a real-world business problem.

## ✨ Key Features

| Feature | Description |
|---|---|
| 📊 Dashboard | Monitor products, revenue, transactions, and low-stock alerts. |
| 📦 Product Management | Add, search, view, and delete grocery products. |
| 🏬 Inventory Management | Track available stock and manage restocking. |
| 🧾 Smart Billing | Generate customer bills with automatic calculations and stock validation. |
| 📄 PDF Receipts | Generate and download professional customer receipts. |
| 📚 Sales History | Access previous transactions and their details. |
| 📈 Business Reports | Review business performance and sales summaries. |
| 🔍 Advanced Analytics | Explore sales trends and product performance when the analytics page is deployed. |

## 🖥️ Application Preview

<p align="center">
  <em>Experience the application through the live deployment.</em>
  <br><br>
  <a href="https://hamdaan-wadaan-general-store-3hwfbprh2wenuajtjulzzp.streamlit.app/">
    <strong>👉 Open Live Application</strong>
  </a>
</p>

*Application screenshots can be added here as the project evolves.*

## 🛠️ Technology Stack

The project uses the following technologies:

| Technology | Application |
|---|---|
| 🐍 Python | Core application development |
| 🧱 OOP | Modular and structured programming |
| 🎨 Streamlit | Interactive web interface |
| 🗄️ SQLite | Persistent local database |
| 🐼 Pandas | Data analysis and reporting |
| 📄 ReportLab | PDF receipt generation |
| 🔧 Git & GitHub | Version control and source management |

## 🏗️ Project Architecture

The project follows a modular structure to separate application logic, database operations, business services, and user interface components.

```text
Hamdaan-Wadaan-General-Store/
│
├── .streamlit/
│   └── config.toml
│
├── database/
│   ├── __init__.py
│   └── db_manager.py
│
├── models/
│   ├── __init__.py
│   └── product.py
│
├── services/
│   ├── __init__.py
│   ├── billing.py
│   ├── cart.py
│   └── inventory.py
│
├── tests/
│   ├── __init__.py
│   └── test_database.py
│
├── utils/
│   ├── __init__.py
│   └── receipt_generator.py
│
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

### 🧩 Architecture Highlights

- **Models:** Represent the application's core business entities.
- **Database:** Handles SQLite database operations and data persistence.
- **Services:** Manage inventory, shopping cart, and billing operations.
- **Utilities:** Handle PDF receipt generation.
- **Tests:** Verify important database operations.
- **App:** Provides the Streamlit-based graphical user interface.

## ⚙️ Installation & Setup

Want to run the project on your own computer? Follow these steps.

### 1. Clone the Repository

```bash
git clone https://github.com/HAMMADULLAH18/Hamdaan-Wadaan-General-Store.git
```

### 2. Navigate to the Project

```bash
cd Hamdaan-Wadaan-General-Store
```

### 3. Create a Conda Environment

```bash
conda create -n ai_lab python=3.11
```

Activate it:

```bash
conda activate ai_lab
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Launch the Application

```bash
python -m streamlit run app.py
```

🎉 That's it! Your application will open in your default web browser.

## 🗄️ Database & Data Management

The application uses **SQLite** as its database system.

Important database operations include:

- Storing and retrieving product information.
- Maintaining sales transactions and individual sale items.
- Updating inventory after successful sales.
- Preserving historical sale details.
- Using database transactions to maintain stock consistency.

> **Deployment Note:** The SQLite database is stored locally and excluded from GitHub. Streamlit Community Cloud's local filesystem is not guaranteed to persist across restarts or redeployments. For real business operations, a persistent hosted database and regular backups are recommended.

## 🧪 Testing

Database functionality can be tested using Python's built-in `unittest` framework.

Run:

```bash
python -m unittest tests.test_database -v
```

The tests cover important operations such as:

- Adding and retrieving products.
- Saving sales and updating inventory.
- Preventing unsuccessful sales from changing stock.

## 🎯 Project Objectives

This project was developed to demonstrate how software engineering concepts can solve practical business problems.

Its primary objectives are:

1. Digitize everyday grocery store operations.
2. Reduce manual billing and inventory calculations.
3. Improve stock monitoring and sales record management.
4. Apply Object-Oriented Programming to a real-world application.
5. Integrate Python, databases, and web technologies into one working system.

## 👨‍💻 Developer

<p align="center">
  <strong>Designed & Developed by</strong>
  <br><br>
  <a href="https://github.com/HAMMADULLAH18">
    <strong>MMaddii</strong>
  </a>
  <br>
  <em>Python Developer | AI & Software Development Enthusiast</em>
  <br><br>
  <a href="https://github.com/HAMMADULLAH18">
    GitHub Profile
  </a>
</p>

---

<p align="center">
  <strong>🏪 Hamdaan & Wadaan Brother's General Store</strong>
  <br>
  <em>Making Everyday Store Management Smarter.</em>
  <br><br>
  © 2026 Hamdaan & Wadaan Brother's General Store
</p>