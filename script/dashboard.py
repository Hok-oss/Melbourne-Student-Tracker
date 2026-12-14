import tkinter as tk
from tkinter import ttk
from database import connect_db
def show_dashboard_page(parent, user_id):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT
                COALESCE(SUM(CASE
                    WHEN transaction_type = 'Income' THEN amount
                    ELSE 0
                END), 0),
                COALESCE(SUM(CASE
                    WHEN transaction_type = 'Expense' THEN amount
                    ELSE 0
                END), 0)
            FROM transactions
            WHERE user_id = ?
        """, (user_id,))
        total_income, total_expenses = cur.fetchone()
        cur.execute("""
            SELECT COALESCE(SUM(current_balance), 0)
            FROM myki_cards
            WHERE user_id = ?
        """, (user_id,))
        myki_balance = cur.fetchone()[0]
        cur.execute("""
            SELECT date, category, transaction_type, amount
            FROM transactions
            WHERE user_id = ?
            ORDER BY transaction_id DESC
            LIMIT 5
        """, (user_id,))
        recent_transactions = cur.fetchall()
    finally:
        conn.close()
    remaining_balance = total_income - total_expenses
    tk.Label(
        parent,
        text="Financial Overview",
        font=("Helvetica", 20, "bold"),
        bg="#f0f2f5",
        fg="#222"
    ).pack(pady=(5, 20))
    cards_frame = tk.Frame(parent, bg="#f0f2f5")
    cards_frame.pack(fill="x", pady=10)
    cards = [
        ("Total Income", total_income, "#27ae60"),
        ("Total Expenses", total_expenses, "#e74c3c"),
        ("Remaining Balance", remaining_balance, "#3498db"),
        ("Myki Balance", myki_balance, "#8e44ad")
    ]
    for title, amount, color in cards:
        card = tk.Frame(
            cards_frame,
            bg=color,
            padx=15,
            pady=20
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
            font=("Helvetica", 12, "bold"),
            bg=color,
            fg="white"
        ).pack()
        tk.Label(
            card,
            text=f"${amount:.2f}",
            font=("Helvetica", 18, "bold"),
            bg=color,
            fg="white"
        ).pack(pady=8)
    tk.Label(
        parent,
        text="Recent Transactions",
        font=("Helvetica", 16, "bold"),
        bg="#f0f2f5",
        fg="#222"
    ).pack(anchor="w", pady=(25, 10))
    columns = ("Date", "Category", "Type", "Amount")
    recent_table = ttk.Treeview(
        parent,
        columns=columns,
        show="headings",
        height=5
    )
    for col in columns:
        recent_table.heading(col, text=col)
        recent_table.column(
            col,
            width=150,
            anchor="center"
        )
    recent_table.pack(fill="x", padx=5)
    for transaction in recent_transactions:
        t_date, category, t_type, amount = transaction
        recent_table.insert(
            "",
            "end",
            values=(
                t_date,
                category,
                t_type,
                f"${amount:.2f}"
            )
        )
    if not recent_transactions:
        tk.Label(
            parent,
            text="No transactions yet. Start by adding your first income or expense!",
            font=("Helvetica", 11),
            bg="#f0f2f5",
            fg="#777"
        ).pack(pady=10)