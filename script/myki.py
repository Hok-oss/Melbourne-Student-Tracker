import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from database import connect_db
def show_myki_page(parent, user_id):
    card_lookup = {}
    def get_total_balance():
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """SELECT SUM(current_balance)
                FROM myki_cards
                WHERE user_id = ?,
                (user_id,)"""
            )
            result = cur.fetchone()[0]
            return result if result is not None else 0.00
        except Exception as error:
            messagebox.showerror("Database Error", str(error))
            return 0.00
        finally:
            conn.close()
    def update_balance_display():
        total_balance = get_total_balance()
        balance_label.config(
            text = f"${total_balance:.2f}"
        )