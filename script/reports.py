import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import csv
from datetime import datetime

from database import connect_db

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def get_monthly_summary(user_id, period):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT
                COALESCE(SUM(
                    CASE
                        WHEN transaction_type = 'Income'
                        THEN amount ELSE 0
                    END
                ), 0),

                COALESCE(SUM(
                    CASE
                        WHEN transaction_type = 'Expense'
                        THEN amount ELSE 0
                    END
                ), 0)
            FROM transactions
            WHERE user_id = ?
            AND substr(date, 1, 7) = ?
        """, (user_id, period))
        result = cur.fetchone()
        income = float(result[0])
        expenses = float(result[1])
        return {
            "income": income,
            "expenses": expenses,
            "remaining": income - expenses
        }
    except sqlite3.Error as error:
        print("Monthly summary error:", error)
        return {
            "income": 0.0,
            "expenses": 0.0,
            "remaining": 0.0
        }
    finally:
        conn.close()
def get_category_spending(user_id, period):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT
                category,
                COALESCE(SUM(amount), 0)
            FROM transactions
            WHERE user_id = ?
            AND transaction_type = 'Expense'
            AND substr(date, 1, 7) = ?
            GROUP BY category
            ORDER BY SUM(amount) DESC
        """, (user_id, period))
        return cur.fetchall()
    except sqlite3.Error as error:
        print("Category spending error:", error)
        return []
    finally:
        conn.close()
def get_monthly_transactions(user_id, period):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT
                transaction_id,
                date,
                category,
                transaction_type,
                amount,
                description
            FROM transactions
            WHERE user_id = ?
            AND substr(date, 1, 7) = ?
            ORDER BY date DESC, transaction_id DESC
        """, (user_id, period))
        return cur.fetchall()
    except sqlite3.Error as error:
        print("Transaction history error:", error)
        return []
    finally:
        conn.close()
def show_reports_page(parent, user_id):
    for widget in parent.winfo_children():
        widget.destroy()
    main_frame = tk.Frame(
        parent,
        bg="#f0f2f5"
    )
    main_frame.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=12
    )
    current_period = datetime.today().strftime("%Y-%m")
    period_var = tk.StringVar(
        value=current_period
    )
    tk.Label(
        main_frame,
        text="Financial Reports",
        font=("Arial", 22, "bold"),
        bg="#f0f2f5",
        fg="#2c3e50"
    ).pack(anchor="w")
    tk.Label(
        main_frame,
        text="Analyse your monthly income and spending.",
        font=("Arial", 10),
        bg="#f0f2f5",
        fg="#7f8c8d"
    ).pack(anchor="w", pady=(3, 10))
    filter_frame = tk.Frame(
        main_frame,
        bg="#f0f2f5"
    )
    filter_frame.pack(
        fill="x",
        pady=8
    )
    tk.Label(
        filter_frame,
        text="Select Month (YYYY-MM):",
        font=("Arial", 10, "bold"),
        bg="#f0f2f5"
    ).pack(side="left", padx=5)
    period_entry = tk.Entry(
        filter_frame,
        textvariable=period_var,
        width=12,
        font=("Arial", 10)
    )
    period_entry.pack(side="left", padx=5)
    summary_frame = tk.Frame(
        main_frame,
        bg="#f0f2f5"
    )
    summary_frame.pack(
        fill="x",
        pady=8
    )
    def create_summary_card(parent, title, color):
        card = tk.Frame(
            parent,
            bg="white",
            highlightbackground="#dfe4ea",
            highlightthickness=1
        )
        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )
        tk.Label(
            card,
            text=title,
            font=("Arial", 10),
            bg="white",
            fg="#7f8c8d"
        ).pack(
            anchor="w",
            padx=12,
            pady=(10, 3)
        )
        value_label = tk.Label(
            card,
            text="$0.00",
            font=("Arial", 18, "bold"),
            bg="white",
            fg=color
        )
        value_label.pack(
            anchor="w",
            padx=12,
            pady=(0, 10)
        )
        return value_label
    income_label = create_summary_card(
        summary_frame,
        "Total Income",
        "#27ae60"
    )
    expenses_label = create_summary_card(
        summary_frame,
        "Total Expenses",
        "#e67e22"
    )
    remaining_label = create_summary_card(
        summary_frame,
        "Remaining Balance",
        "#2980b9"
    )
    chart_frame = tk.Frame(
        main_frame,
        bg="#f0f2f5"
    )
    chart_frame.pack(
        fill="both",
        expand=True,
        pady=8
    )
    table_frame = tk.LabelFrame(
        main_frame,
        text="Monthly Transaction History",
        font=("Arial", 10, "bold"),
        bg="white",
        padx=8,
        pady=8
    )
    table_frame.pack(
        fill="both",
        expand=True,
        pady=5
    )
    columns = (
        "ID",
        "Date",
        "Category",
        "Type",
        "Amount",
        "Description"
    )
    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=5
    )
    for column in columns:
        tree.heading(column, text=column)
    tree.column("ID", width=45, anchor="center")
    tree.column("Date", width=90, anchor="center")
    tree.column("Category", width=110, anchor="center")
    tree.column("Type", width=85, anchor="center")
    tree.column("Amount", width=100, anchor="center")
    tree.column("Description", width=180, anchor="w")
    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview
    )
    tree.configure(
        yscrollcommand=scrollbar.set
    )
    tree.pack(
        side="left",
        fill="both",
        expand=True
    )
    scrollbar.pack(
        side="right",
        fill="y"
    )
    def refresh_reports():
        period = period_var.get().strip()
        try:
            datetime.strptime(period, "%Y-%m")
        except ValueError:
            messagebox.showerror(
                "Invalid Month",
                "Please enter the month using YYYY-MM."
            )
            return
        summary = get_monthly_summary(
            user_id,
            period
        )
        income = summary["income"]
        expenses = summary["expenses"]
        remaining = summary["remaining"]
        income_label.config(
            text=f"${income:.2f}"
        )
        expenses_label.config(
            text=f"${expenses:.2f}"
        )
        remaining_label.config(
            text=f"${remaining:.2f}",
            fg="#27ae60" if remaining >= 0 else "#e74c3c"
        )
        category_data = get_category_spending(
            user_id,
            period
        )
        transactions = get_monthly_transactions(
            user_id,
            period
        )
        for item in tree.get_children():
            tree.delete(item)
        for transaction in transactions:
            tree.insert(
                "",
                "end",
                values=(
                    transaction[0],
                    transaction[1],
                    transaction[2],
                    transaction[3],
                    f"${float(transaction[4]):.2f}",
                    transaction[5] or ""
                )
            )
        for widget in chart_frame.winfo_children():
            widget.destroy()
        figure = Figure(
            figsize=(9, 2.8),
            dpi=100
        )
        bar_ax = figure.add_subplot(121)
        bar_ax.bar(
            ["Income", "Expenses"],
            [income, expenses],
            color=["#27ae60", "#e67e22"],
            width=0.5
        )
        bar_ax.set_title(
            "Income vs Expenses",
            fontsize=11,
            fontweight="bold"
        )
        bar_ax.set_ylabel("Amount ($)")
        bar_ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.3
        )
        pie_ax = figure.add_subplot(122)
        if category_data:
            labels = [
                row[0] for row in category_data
            ]
            amounts = [
                float(row[1]) for row in category_data
            ]
            pie_ax.pie(
                amounts,
                labels=labels,
                autopct="%1.1f%%",
                startangle=90
            )
            pie_ax.set_title(
                "Spending by Category",
                fontsize=11,
                fontweight="bold"
            )
        else:
            pie_ax.text(
                0.5,
                0.5,
                "No expense data",
                horizontalalignment="center",
                verticalalignment="center"
            )
            pie_ax.set_title(
                "Spending by Category"
            )
        figure.tight_layout()
        canvas = FigureCanvasTkAgg(
            figure,
            master=chart_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )
    def export_report():
        period = period_var.get().strip()
        try:
            datetime.strptime(period, "%Y-%m")
        except ValueError:
            messagebox.showerror(
                "Invalid Month",
                "Please enter the month using YYYY-MM."
            )
            return
        summary = get_monthly_summary(
            user_id,
            period
        )
        category_data = get_category_spending(
            user_id,
            period
        )
        transactions = get_monthly_transactions(
            user_id,
            period
        )
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[
                ("CSV files", "*.csv")
            ],
            initialfile=f"financial_report_{period}.csv"
        )
        if not file_path:
            return
        try:
            with open(
                file_path,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as file:
                writer = csv.writer(file)
                writer.writerow([
                    "Melbourne Student Tracker Financial Report"
                ])
                writer.writerow([
                    "Report Month",
                    period
                ])
                writer.writerow([])
                writer.writerow([
                    "Financial Summary"
                ])
                writer.writerow([
                    "Total Income",
                    summary["income"]
                ])
                writer.writerow([
                    "Total Expenses",
                    summary["expenses"]
                ])
                writer.writerow([
                    "Remaining Balance",
                    summary["remaining"]
                ])
                writer.writerow([])
                writer.writerow([
                    "Spending by Category"
                ])
                writer.writerow([
                    "Category",
                    "Amount"
                ])
                for category, amount in category_data:
                    writer.writerow([
                        category,
                        amount
                    ])
                writer.writerow([])
                writer.writerow([
                    "Transaction History"
                ])
                writer.writerow([
                    "Transaction ID",
                    "Date",
                    "Category",
                    "Type",
                    "Amount",
                    "Description"
                ])
                for transaction in transactions:
                    writer.writerow(transaction)
            messagebox.showinfo(
                "Export Successful",
                "Your financial report was exported successfully!"
            )
        except (OSError, csv.Error) as error:
            messagebox.showerror(
                "Export Error",
                f"Could not export report:\n{error}"
            )
    button_frame = tk.Frame(
        main_frame,
        bg="#f0f2f5"
    )
    button_frame.pack(
        fill="x",
        pady=8
    )
    tk.Button(
        button_frame,
        text="Generate Report",
        command=refresh_reports,
        bg="#3498db",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=12
    ).pack(
        side="left",
        padx=5
    )
    tk.Button(
        button_frame,
        text="Export CSV",
        command=export_report,
        bg="#27ae60",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=12
    ).pack(
        side="left",
        padx=5
    )
    refresh_reports()
