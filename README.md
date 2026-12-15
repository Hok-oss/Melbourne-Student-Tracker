# Melbourne Myki & Student Budget Tracker

A Python desktop application designed to help Melbourne students manage their personal finances, track Myki card activity, and organise monthly budgets in one place.

Built with **Python, Tkinter, SQLite, and Matplotlib**, this project combines financial tracking with practical transport budgeting to help students better understand and manage their money.

---

## Overview

Managing money while studying can be challenging, especially when balancing rent, groceries, transport, university expenses, and other everyday costs.

The Melbourne Myki & Student Budget Tracker provides a centralised desktop application where students can record income and expenses, monitor Myki balances, set spending limits, and review their financial activity.

The application uses a local SQLite database to store user information and financial records.

## Why I Built It

I built this project to strengthen my Python programming and software development skills while creating something relevant to everyday student life in Melbourne.

I wanted to go beyond simple beginner projects and develop an application that combines multiple practical features, including database management, user authentication, financial calculations, data visualisation, and a graphical user interface.

---

## Features

### 1. User Authentication
- User registration and login.
- Password hashing using PBKDF2-HMAC-SHA256.
- Individual password salts.
- User-specific financial records.
- Input validation for account registration and login.

### 2. Financial Dashboard
- View total income and expenses.
- Calculate remaining balance.
- Monitor combined Myki card balances.
- Display recent financial transactions.
- Provide an overview of personal finances.

### 3. Income and Expense Management
- Add, view, and delete transactions.
- Record both income and expenses.
- Organise transactions using categories:
  - Food
  - Groceries
  - Rent
  - Transport
  - Shopping
  - Entertainment
  - University
  - Other
- Record transaction descriptions and dates.
- Validate transaction amounts before saving.

### 4. Myki Card Management
- Add and manage multiple Myki cards.
- Manually record current card balances.
- Record Myki top-ups.
- Record simulated transport expenses.
- Validate transactions against available card balances.
- View Myki transaction history.

**Note:** Myki balances and transactions are entered manually. This application does not connect to the official Myki system or use an official Myki API.

### 5. Monthly Budget Management
- Set monthly spending limits.
- Allocate budgets to different expense categories.
- Compare actual spending against allocated budgets.
- Monitor remaining budget amounts.
- Update budget allocations.

### 6. Financial Reports and Analytics
- Review income and expense summaries.
- Analyse spending patterns.
- Visualise financial information using Matplotlib.
- Review transaction records.
- Export financial records to CSV.

---

## Technical Highlights

| Area | Implementation |
|---|---|
| Programming language | Python |
| GUI framework | Tkinter and ttk |
| Database | SQLite |
| Data visualisation | Matplotlib |
| Authentication | PBKDF2-HMAC-SHA256 |
| Database operations | SQL and CRUD |
| Data export | CSV |
| Version control | Git and GitHub |

### Key Development Concepts

- **Modular architecture:** Separates application functionality into individual Python modules.
- **Database management:** Uses SQLite to store users, transactions, Myki records, and budget information.
- **Password security:** Stores password hashes rather than plain-text passwords.
- **User data separation:** Uses user IDs to associate records with their respective accounts.
- **Input validation:** Checks user input before performing database operations.
- **Error handling:** Uses appropriate exception handling and database transaction management.
- **Data visualisation:** Uses Matplotlib to present financial information visually.

---

## Project Structure

```text
Melbourne-Student-Tracker/
│
├── assets/
│   ├── dashboard.png
│   ├── expense.png
│   ├── myki.png
│   ├── budget.png
│   └── report.png
│
├── database/
│   └── tracker.db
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
├── requirements.txt
├── README.md
└── LICENSE
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Application entry point, navigation, and authentication interface |
| `database.py` | Database connection, table creation, and authentication functions |
| `dashboard.py` | Financial overview and dashboard information |
| `expenses.py` | Income and expense transaction management |
| `myki.py` | Myki card and transport transaction management |
| `budget.py` | Monthly budget management |
| `reports.py` | Financial reports, analytics, and CSV export |

The SQLite database is generated locally by the application and is not intended to be committed with personal user data.

---

## Application Screenshots

### Dashboard
![Dashboard](assets/dashboard.png)

### Expense Management
![Expense Management](assets/expense.png)

### Myki Management
![Myki Management](assets/myki.png)

### Monthly Budget
![Monthly Budget](assets/budget.png)

### Financial Reports
![Financial Reports](assets/report.png)

---

## Installation and Setup

### Requirements

- Python 3.10 or later
- Tkinter
- SQLite
- Matplotlib
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Hok-oss/Melbourne-Student-Tracker.git
```

### 2. Navigate to the Project Directory

```bash
cd Melbourne-Student-Tracker
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 4. Activate the Virtual Environment

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python script/main.py
```

The application will initialise its local SQLite database when required.

---

## Security and Data Management

The application incorporates several basic security and data management practices:

- Passwords are hashed using PBKDF2-HMAC-SHA256 with individual salts.
- Plain-text passwords are not stored in the database.
- User IDs are used to associate financial records with individual accounts.
- SQLite foreign-key enforcement is enabled through the database connection.
- Input validation helps prevent invalid financial transactions.
- Database operations use parameterised SQL queries.

**Important:** This is an educational portfolio project, not a production-ready financial application. It has not been designed as a replacement for professional financial software or an official Myki service.

---

## Testing

The following scenarios are relevant to evaluating the application's functionality:

| Test Area | Test Scenario |
|---|---|
| Registration | Register a new user with valid information |
| Login | Sign in using valid and invalid credentials |
| Transactions | Add and delete income and expense records |
| User separation | Verify that users only access their own records |
| Myki | Record top-ups and transport expenses |
| Budget | Create and update monthly spending limits |
| Reports | Review financial summaries and export records |
| Validation | Test empty, invalid, zero, and negative amounts |

Testing results should be documented after each scenario has been executed.

---

## Future Improvements

Potential improvements for future versions include:

- Automated unit and integration testing.
- Monthly and yearly financial comparisons.
- More detailed spending analytics.
- Improved interface accessibility and responsiveness.
- Additional chart types and financial visualisations.
- More comprehensive reporting and export options.
- Improved application packaging for easier installation.

---

## What I Learned

Through developing this project, I gained practical experience in:

- Python programming and object-oriented programming.
- Building desktop interfaces with Tkinter.
- Designing and managing relational databases with SQLite.
- Implementing CRUD operations.
- Creating user authentication and password hashing.
- Handling user input and application errors.
- Performing financial calculations.
- Presenting data with Matplotlib.
- Organising a project using modular architecture.
- Using Git and GitHub for version control and project documentation.

---

## Author

**Chhay Hok Heng**

Foundation Studies of IT — RMIT University

Developed as a personal software development portfolio project.

**GitHub Repository:**  
[Melbourne Myki & Student Budget Tracker](https://github.com/Hok-oss/Melbourne-Student-Tracker)

---

## License

This project is licensed under the [MIT License](LICENSE).

Copyright (c) 2026 Chhay Hok Heng.

You are free to use, copy, modify, distribute, and sublicense this software, subject to the conditions of the MIT License.