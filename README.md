# Melbourne Myki & Student Budget Tracker

**A Personal Finance Management Desktop Application for Melbourne Students**

A Python-based desktop application designed to help students manage their personal finances, monitor Myki card balances, track everyday expenses, and plan monthly budgets through a centralised interface.

The application combines financial management and public transport expense tracking to provide students with a practical overview of their spending habits and available funds.

---

## Overview

Managing personal finances while studying can be challenging. Students often need to balance income, accommodation, groceries, transportation, university expenses, and other daily costs.

The Melbourne Myki & Student Budget Tracker addresses this challenge by providing an integrated platform for recording financial transactions, monitoring transport spending, and managing monthly budgets.

The application features a graphical user interface built with Python Tkinter and uses SQLite for persistent data storage.

## Key Features

### 01. User Authentication
- User registration and login.
- Secure password hashing.
- Individual user accounts.
- User-specific financial records.

### 02. Financial Dashboard
- Overview of total income and expenses.
- Automatic remaining-balance calculation.
- Combined Myki card balance overview.
- Recent financial transaction history.
- Centralised navigation across application modules.

### 03. Expense & Income Management
- Record income and expenditure.
- Categorise financial transactions.
- View and manage transaction records.
- Delete existing transactions.
- Store transaction dates and descriptions.

**Supported categories:**
- Food
- Groceries
- Rent
- Transport
- Shopping
- Entertainment
- University
- Other

### 04. Myki Card Management
- Register and manage multiple Myki cards.
- Manually record Myki top-ups.
- Record simulated public transport expenses.
- Automatically calculate remaining card balances.
- Validate available balances before deducting travel expenses.
- Maintain a history of Myki transactions.

*Note: Myki balances and travel expenses are managed manually within the application. No official Myki API integration is used.*

### 05. Monthly Budget Planner
- Create monthly spending budgets.
- Allocate budgets to different expense categories.
- Monitor actual spending against budget limits.
- Calculate remaining budget amounts.
- Update and manage existing budgets.

### 06. Financial Reports & Analytics
- Generate financial summaries.
- Visualise financial information through charts.
- Review transaction records.
- Export financial data into CSV format.

---

## Technology Stack

| Technology | Application |
|---|---|
| Python | Core application development |
| Tkinter | Graphical user interface |
| SQLite | Relational database management |
| Matplotlib | Data visualisation and charts |
| SQL | Database queries and data manipulation |
| Git | Version control |
| GitHub | Source code management |

## Application Architecture

The application follows a modular structure, separating its main features into individual Python modules.

```text
Melbourne-Student-Tracker/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── assets/
│   ├── budget.png
│   ├── dashboard.png
│   ├── expense.png
│   ├── myki.png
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
├── tests/
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point, authentication and navigation |
| `database.py` | Database connections, schema creation and authentication functions |
| `dashboard.py` | Financial overview and recent transactions |
| `expenses.py` | Income and expense management |
| `myki.py` | Myki card, top-up and travel expense management |
| `budget.py` | Monthly budget creation and monitoring |
| `reports.py` | Financial reporting, charts and CSV export |

## Database Design

SQLite is used as the application's relational database.

The database manages the following primary data entities:

- **Users:** Account information and authentication data.
- **Transactions:** Income and expense records.
- **Myki Cards:** Card details and current balances.
- **Myki History:** Myki top-up and travel transactions.
- **Budgets:** Monthly budget allocations and spending limits.

Financial records are associated with individual user accounts to maintain separation between users' data.

The database is initialised through `database.py` when the application starts.

## Installation & Setup

### Prerequisites

- Python 3.10 or later.
- pip package manager.
- macOS, Windows or Linux with Tkinter support.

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

### 6. Launch the application

```bash
python script/main.py
```

The application will initialise its SQLite database when the database setup function is called.

## Screenshots

| Dashboard | Expenses Tracker |
|---|---|
| ![Dashboard](assets/dashboard.png) | ![Expenses Tracker](assets/expense.png) |

| Myki Tracker | Budget Planner |
|---|---|
| ![Myki Tracker](assets/myki.png) | ![Budget Planner](assets/budget.png) |

| Financial Reports |
|---|
| ![Financial Reports](assets/report.png) |

## Development Objectives

This project was developed to apply practical software development concepts through the design and implementation of a functional desktop application.

Key learning objectives include:

- Developing modular applications using Python.
- Designing graphical user interfaces with Tkinter.
- Implementing relational database structures using SQLite.
- Performing CRUD (Create, Read, Update and Delete) operations.
- Implementing user authentication and password hashing.
- Applying financial calculations and transaction validation.
- Integrating data visualisation into desktop applications.
- Managing application development through Git and GitHub.
- Testing, debugging and improving application functionality.

## Future Development

Potential areas for further development include:

- Enhanced financial analytics and spending trends.
- More detailed monthly financial comparisons.
- Improved interface responsiveness and accessibility.
- Automated software testing.
- Additional data visualisation features.

## Project Information

| Attribute | Details |
|---|---|
| Project Name | Melbourne Myki & Student Budget Tracker |
| Project Type | Desktop Application |
| Programming Language | Python |
| Database | SQLite |
| Interface | Tkinter |
| Development Status | Core features implemented |

---

## Author
**Chhay Hok Heng** — Foundation Studies of IT student, RMIT University
