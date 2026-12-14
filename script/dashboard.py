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