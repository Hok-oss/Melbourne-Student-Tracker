# Melbourne Myki & Student Budget Tracker

**A Desktop Personal Finance and Myki Expense Management Application for Melbourne Students**

A modular desktop application developed using **Python, Tkinter, SQLite and Matplotlib** to help Melbourne students manage everyday finances, monitor Myki card balances, plan monthly budgets and analyse their spending through financial reports.

---

## Overview

Managing personal finances while studying in Melbourne can be challenging. Between accommodation, groceries, university expenses, public transport and everyday purchases, students need an organised way to manage their money and understand their spending habits.

The **Melbourne Myki & Student Budget Tracker** addresses this challenge by bringing essential financial management features together in one desktop application.

The application provides a centralised platform for recording income and expenses, managing multiple Myki cards, planning monthly budgets and reviewing financial activity through visual reports.

Rather than relying on separate spreadsheets or applications, users can manage their everyday financial activities through a single, structured interface.

## Why I Built It

I developed this project to address a practical problem faced by students: managing everyday expenses while balancing the cost of living and studying in Melbourne.

Rent, groceries, public transport and university-related expenses can quickly accumulate. I wanted to create an application that would make these financial activities easier to record, organise and monitor.

Beyond solving a practical problem, this project allowed me to apply software development concepts through a real-world application.

During development, I focused on building a modular software architecture, designing a relational database, implementing user authentication, managing financial records and introducing validation to ensure reliable financial operations.

My objective was to develop more than a basic expense tracker. I wanted to create a functional desktop application that demonstrates how different software components can work together to solve an everyday problem.

---

## Key Features

### 01. User Authentication & Account Management

Provides individual user accounts and authentication functionality.

- User registration and login.
- Password hashing using PBKDF2-HMAC-SHA256.
- Individual salts for password protection.
- Constant-time password verification.
- User-specific financial records.
- Account-based data separation.

### 02. Financial Dashboard

Provides a centralised overview of the user's financial activity.

- Displays total recorded income and expenses.
- Automatically calculates the remaining financial balance.
- Displays combined balances across registered Myki cards.
- Shows recent financial transactions.
- Provides navigation between application modules.

### 03. Expense & Income Management

Allows users to record, organise and manage everyday financial transactions.

- Add income and expense transactions.
- View existing financial records.
- Delete selected transactions.
- Categorise income and expenses.
- Store transaction descriptions and dates.
- Track everyday spending across multiple categories.

**Supported expense categories:**

| Category | Examples |
|---|---|
| Food | Meals and dining |
| Groceries | Supermarket purchases |
| Rent | Accommodation expenses |
| Transport | Public transport and travel |
| Shopping | Personal purchases |
| Entertainment | Leisure activities |
| University | Education-related expenses |
| Other | Miscellaneous spending |

### 04. Myki Card Management

Provides a manual system for monitoring multiple Myki cards and recording public transport expenses.

- Add and manage multiple Myki cards.
- Manually record Myki top-ups.
- Record simulated public transport expenses.
- Automatically deduct travel expenses from the selected card balance.
- Validate available balances before processing deductions.
- View individual Myki transaction histories.
- Monitor combined balances across registered cards.

**Myki integration disclaimer:** All Myki balances, top-ups and travel expenses are entered manually. The application does not connect to an official Myki API or retrieve live card information.

### 05. Monthly Budget Planner

Helps users establish spending limits and monitor their monthly expenses.

- Create monthly budgets by expense category.
- Set individual spending limits.
- Compare allocated budgets against actual expenses.
- Calculate remaining budget amounts.
- Monitor spending across different categories.
- Update and manage existing budget allocations.

### 06. Financial Reports & Analytics

Transforms financial records into visual information to help users understand their spending.

- Generate financial summaries.
- Visualise financial information using Matplotlib.
- Review recorded income and expenses.
- Analyse spending across different categories.
- Export financial records into CSV format.
- Provide a clearer overview of personal financial activity.

---

## Technical Highlights

### Modular Software Architecture
Application functionality is separated into dedicated Python modules. This improves code organisation, readability, maintainability and the ability to extend individual components.

### Relational Database Management
SQLite provides persistent data storage for user accounts, financial transactions, Myki cards, transaction histories and monthly budgets.

### Secure Password Storage
Passwords are processed using PBKDF2-HMAC-SHA256 with individual salts instead of being stored as plaintext. Password verification uses constant-time comparison.

### User-Specific Data Management
Financial records are associated with authenticated user accounts through `user_id`, supporting account-level data separation.

### Input Validation
User inputs, financial amounts and available Myki balances are validated before relevant operations are processed.

### Database Transaction Management
Database commits and rollbacks help maintain data consistency when performing database operations.

### Data Visualisation
Matplotlib is integrated to transform financial records into charts and visual reports.

### Data Export
CSV export functionality allows financial records to be used outside the application for additional review and analysis.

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

## Application Architecture

The application follows a modular architecture in which each Python module is responsible for a specific area of functionality.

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

### Database Design

The application uses SQLite as its relational database management system.

The database consists of five main tables:

| Table | Responsibility |
|---|---|
| `users` | Stores user account information and password hashes |
| `transactions` | Stores income and expense records |
| `myki_cards` | Stores registered Myki cards and current balances |
| `myki_history` | Records Myki top-ups and travel expenses |
| `budgets` | Stores monthly budget allocations |

User-specific financial records are associated with their respective accounts through `user_id`.

This structure supports organised data storage, account-level data separation and relationships between different application components.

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
├── LICENSE
├── README.md
└── requirements.txt
```

The SQLite database is generated locally when the application initialises its database setup.

---

## Application Screenshots

The following screenshots showcase the application's main interfaces and demonstrate how its different modules work together.

### Financial Dashboard

An overview of recorded income, expenses, remaining balance and Myki card balances.

![Financial Dashboard](assets/dashboard.png)

### Expenses Tracker

Manage income and expenses through categorised financial transactions.

![Expenses Tracker](assets/expenses.png)

### Myki Card Management

Monitor multiple Myki cards, record top-ups and manage simulated travel expenses.

![Myki Tracker](assets/myki.png)

### Monthly Budget Planner

Set spending limits and compare budget allocations against actual expenses.

![Monthly Budget Planner](assets/budget.png)

### Financial Reports & Analytics

Review financial information through visual reports and data exports.

![Financial Reports](assets/reports.png)

---

## Installation & Setup

### Prerequisites

Ensure the following are installed:

- Python 3.10 or later.
- pip package manager.
- Git.
- Tkinter support in your Python installation.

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

```powershell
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

The application initialises its SQLite database through the database setup function when launched.

---

## Data Management & Security Considerations

The application incorporates several measures to support responsible handling of user information.

- Passwords are stored as derived password hashes rather than plaintext passwords.
- Individual salts are used during password hashing.
- Financial records are associated with user accounts.
- SQLite foreign-key enforcement supports relational integrity.
- Input validation helps prevent invalid financial operations.
- Database transactions support consistent data updates.
- The local SQLite database is generated and maintained on the user's machine.

**Privacy consideration:** Users should not commit their local database or private application data to a public repository. The `.gitignore` file should exclude generated database files and other sensitive local information.

---

## Testing & Quality Assurance

Testing is important for ensuring that the application behaves correctly and handles unexpected situations appropriately.

The following areas are intended to be covered through manual and automated testing:

| Testing Area | Test Scenario |
|---|---|
| Authentication | Register an account and log in |
| Authentication | Reject incorrect passwords |
| Registration | Prevent duplicate email registration |
| Data Separation | Ensure users cannot access another user's records |
| Transactions | Validate financial amounts before saving |
| Expenses | Add, view and delete financial transactions |
| Myki | Record top-ups and update card balances |
| Myki | Prevent deductions exceeding available balances |
| Budget | Compare actual spending against allocated limits |
| Reports | Verify financial summaries and chart calculations |
| CSV Export | Confirm exported records contain expected information |

Automated unit and integration testing will be expanded as the project develops.

---

## Future Improvements

Although the application provides its core financial management functionality, several opportunities remain for further development.

### Testing & Reliability
- Expand automated unit and integration testing.
- Improve error handling and edge-case coverage.
- Strengthen database integrity checks.

### Financial Analytics
- Introduce more detailed monthly spending comparisons.
- Add historical financial trends.
- Provide additional spending insights and visualisations.

### User Experience
- Improve interface responsiveness and accessibility.
- Refine dashboard layouts and navigation.
- Introduce additional interface customisation.

### Application Development
- Expand financial reporting capabilities.
- Improve data export options.
- Explore additional ways to organise and analyse financial records.

---

## Learning Outcomes

Developing this project has provided practical experience in several areas of software development:

- **Python Programming:** Applying Python to develop a functional desktop application.
- **GUI Development:** Designing interactive interfaces using Tkinter and ttk.
- **Database Design:** Creating and managing relational database structures using SQLite.
- **SQL & CRUD Operations:** Implementing Create, Read, Update and Delete operations.
- **Authentication:** Understanding password hashing, salts and password verification.
- **Software Architecture:** Organising application functionality into independent modules.
- **Data Validation:** Handling user inputs and validating financial operations.
- **Error Handling:** Managing database operations and unexpected application errors.
- **Data Visualisation:** Presenting financial information through Matplotlib.
- **Version Control:** Managing source code