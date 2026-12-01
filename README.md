\# Hamdaan \& Wadaan Brother's General Store



\*\*Inventory and Billing Management System\*\*



A Python-based inventory and billing management application designed for a small grocery store. This project combines Object-Oriented Programming (OOP), SQLite database management, and Streamlit to simplify product management, stock tracking, billing, and sales reporting.



\## Live Application



\[Launch Hamdaan \& Wadaan General Store](https://hamdaan-wadaan-general-store-3hwfbprh2wenuajtjulzzp.streamlit.app/)



\## GitHub Repository



\[View Source Code on GitHub](https://github.com/HAMMADULLAH18/Hamdaan-Wadaan-General-Store)



\## Key Features



\- \*\*Dashboard:\*\* Overview of products, revenue, transactions, and low-stock items.

\- \*\*Product Management:\*\* Add, search, view, and delete products.

\- \*\*Inventory Management:\*\* Monitor stock levels and restock products.

\- \*\*Billing System:\*\* Create customer bills with automatic calculations and stock validation.

\- \*\*PDF Receipts:\*\* Generate and download customer receipts.

\- \*\*Sales History:\*\* View previous transactions and their details.

\- \*\*Business Reports:\*\* Review business and sales summaries.

\- \*\*Advanced Analytics:\*\* Sales trends and product performance analysis, when the analytics page is included.



\## Technologies Used



| Technology | Purpose |

|---|---|

| Python | Core programming language |

| OOP | Application architecture |

| Streamlit | Web application interface |

| SQLite | Database management |

| Pandas | Data analysis |

| ReportLab | PDF receipt generation |

| Git \& GitHub | Version control and source hosting |



\## Project Structure



```text

Small\_Business\_Inventory\_Billing\_System/

│

├── .streamlit/

│   └── config.toml

│

├── database/

│   ├── \_\_init\_\_.py

│   └── db\_manager.py

│

├── models/

│   ├── \_\_init\_\_.py

│   └── product.py

│

├── services/

│   ├── \_\_init\_\_.py

│   ├── billing.py

│   ├── cart.py

│   └── inventory.py

│

├── tests/

│   ├── \_\_init\_\_.py

│   └── test\_database.py

│

├── utils/

│   ├── \_\_init\_\_.py

│   └── receipt\_generator.py

│

├── app.py

├── main.py

├── requirements.txt

└── README.md

```



\## Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/HAMMADULLAH18/Hamdaan-Wadaan-General-Store.git

```



\### 2. Open the project directory



```bash

cd Hamdaan-Wadaan-General-Store

```



\### 3. Create and activate a Conda environment



```bash

conda create -n ai\_lab python=3.11

conda activate ai\_lab

```



\### 4. Install dependencies



```bash

python -m pip install -r requirements.txt

```



\### 5. Run the application



```bash

python -m streamlit run app.py

```



The application will open in your browser.



\## Database Information



The application uses SQLite for local data storage.



\- Product information is stored in the database.

\- Sales transactions and sale items are saved.

\- Stock is updated after successful sales.

\- Database transactions help protect stock consistency.



\*\*Important:\*\* The local database file is excluded from GitHub. Streamlit Community Cloud's local filesystem should not be considered permanent storage. A persistent hosted database is recommended for real business use.



\## Running Tests



Run the database unit tests using:



```bash

python -m unittest tests.test\_database -v

```



\## Project Purpose



This project demonstrates how Python Object-Oriented Programming can be applied to a practical business problem. It brings together software development, database operations, web application development, and basic business analytics.



\## Developer



\*\*Designed \& Developed by MMaddii\*\*



\*\*Business:\*\* Hamdaan \& Wadaan Brother's General Store



\---



© 2026 Hamdaan \& Wadaan Brother's General Store



