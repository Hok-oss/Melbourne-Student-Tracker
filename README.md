# Melbourne Myki & Student Budget Tracker

**A Desktop Personal Finance and Myki Expense Management Application for Melbourne Students**

A modular Python desktop application built with Tkinter, SQLite and Matplotlib to help Melbourne students manage everyday expenses, monitor Myki card balances, plan monthly budgets and generate financial reports.

---

## Overview

Managing personal finances while studying in Melbourne can be challenging. Students need to balance income, rent, groceries, university expenses and public transport costs while keeping track of their available money.

The Melbourne Myki & Student Budget Tracker brings these financial activities together in one desktop application. It provides a centralised platform for recording income and expenses, monitoring manually entered Myki transactions, managing monthly budgets and reviewing financial information.

## Why I Built It

I developed this project to address a practical problem faced by students: managing everyday expenses while balancing the cost of living and studying in Melbourne.

Rather than separating financial records and transport expenses across different applications or spreadsheets, I wanted to build a single tool that makes personal budgeting more organised and accessible.

This project also gave me an opportunity to apply software development concepts through a practical application, from designing a graphical user interface and structuring a relational database to implementing authentication, data management and financial calculations.

---

## Key Features

### 01. User Authentication
- User registration and login.
- Password hashing using PBKDF2-HMAC-SHA256.
- Individual user accounts.
- User-specific financial records.

### 02. Financial Dashboard
- Displays total income and expenses.
- Calculates the remaining financial balance.
- Displays combined Myki card balances.
- Shows recent financial transactions.
- Provides navigation between application modules.

### 03. Expense & Income Management
- Record, view and delete financial transactions.
- Categorise income and expenses.
- Store transaction descriptions and dates.
- Track everyday spending across multiple categories.

**Supported expense categories:**
- Food
- Groceries
- Rent
- Transport
- Shopping
- Entertainment
- University
- Other

### 04. Myki Card Management
- Add and manage multiple Myki cards.
- Manually record Myki top-ups.
- Record simulated public transport expenses.
- Automatically deduct travel expenses from the selected card balance.
- Validate available balances before processing deductions.
- View Myki transaction history.

*Note: Myki balances, top-ups and travel expenses are entered manually. This application does not use an official Myki API.*

### 05. Monthly Budget Planner
- Create monthly budgets by expense category.
- Set individual spending limits.
- Compare allocated budgets against actual expenses.
- Monitor remaining budget amounts.
- Update and manage existing budget allocations.

### 06. Financial Reports & Analytics
- Generate financial summaries.
- Visualise financial information using Matplotlib.
- Review financial transaction records.
- Export financial data into CSV format.

---

## Technical Highlights

- **Modular Architecture:** Separates application functionality into dedicated Python modules to improve readability, maintainability and organisation.
- **Relational Database Management:** Uses SQLite to manage users, transactions, Myki cards, Myki history and monthly budgets.
- **Secure Password Storage:** Uses PBKDF2-HMAC-SHA256 password hashing with individual salts and constant-time password verification.
- **User-Specific Data Management:** Associates financial records with user accounts through `user_id` to separate individual users' data.
- **Input Validation:** Validates user input, financial amounts and available Myki balances before processing transactions.
- **Database Transactions:** Uses database commits and rollbacks to manage successful operations and database errors.
- **Data Visualisation:** Integrates Matplotlib to present financial information through charts and visual reports.

---

## Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Programming Language | Python 3.10+ | Application logic and data processing |
| GUI Framework | Tkinter / ttk | Desktop interface and user interaction |
| Database | SQLite | Relational data storage |
| Database Interface | sqlite3 | Database connections and SQL queries |
| Data Visualisation | Matplotlib | Financial charts and reports |
| Version Control | Git | Source code version management |
| Repository Hosting | GitHub | Project hosting and collaboration |

---

## Project Structure

```text
Melbourne-Student-Tracker/
│
├── assets/
│   ├── dashboard.png
│   ├── expenses.png
│   ├── myki.png
│   ├── budget.png
│   └── reports.png
│
├── database/
│   └── (SQLite database generated locally)
│
├── script/
│   ├── main.py
│   ├── database.py
│   ├── dashboard.py
│   ├── expenses.py
│   ├── myki.py
│   ├── budget.py
│   └── reports.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point, authentication interface and navigation |
| `database.py` | SQLite connections, database schema and authentication functions |
| `dashboard.py` | Financial overview and recent transactions |
| `expenses.py` | Income and expense management |
| `myki.py` | Myki card management, top-ups, travel deductions and history |
| `budget.py` | Monthly budget creation and spending management |
| `reports.py` | Financial reports, Matplotlib charts and CSV export |

---

## Installation & Setup

### Prerequisites

- Python 3.10 or later.
- pip package manager.
- Git.
- Tkinter support in your Python installation.

### 1. Clone the repository

```bash
git clone https://github.com/Hok-oss/Melbourne-Student-Tracker.git
```

### 2. Navigate to the project directory

```bash
cd Melbourne-Student-Tracker
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python script/main.py
```

The application initialises its SQLite database through the database setup function when launched.

---

## Application Screenshots

The following screenshots demonstrate the main interfaces of the application.

### Dashboard

![Dashboard](assets/dashboard.png)

### Expenses Tracker

![Expenses Tracker](assets/expenses.png)

### Myki Tracker

![Myki Tracker](assets/myki.png)

### Monthly Budget Planner

![Monthly Budget Planner](assets/budget.png)

### Financial Reports

![Financial Reports](assets/reports.png)

---

## Future Improvements

- Expand automated unit and integration testing.
- Introduce more detailed monthly spending comparisons.
- Add additional financial analytics and spending insights.
- Improve interface responsiveness and accessibility.
- Introduce additional data visualisation features.

---

## Learning Outcomes

Through this project, I have developed practical experience in:

- Python programming and modular application development.
- GUI development using Tkinter.
- Relational database design and SQL.
- CRUD (Create, Read, Update and Delete) operations.
- User authentication and password hashing.
- Input validation and error handling.
- Financial calculations and data management.
- Data visualisation using Matplotlib.
- Version control and project organisation using Git.

---

## Author

**Chhay Hok Heng**

Foundation Studies of IT — RMIT University

**Project:** Melbourne Myki & Student Budget Tracker  
**Language:** Python  
**Application Type:** Desktop Application  
**Repository:** [Melbourne-Student-Tracker](https://github.com/Hok-oss/Melbourne-Student-Tracker)

---

*Developed as a personal software development portfolio project.*