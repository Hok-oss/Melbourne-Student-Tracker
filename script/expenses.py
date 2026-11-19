import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from database import connect_db
CURRENT_USER_ID = 1
def add_transaction(amount, category, t_type, desc):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
                    INSERT into transactions (user_id, amount, category, transaction_type, description, date)
                    VALUES (?, ?, ?, ?, ?, ?))""", (CURRENT_USER_ID, amount, category, t_type, desc, date.today().isoformat()))
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print("DB error:", e)
        return False
    finally:
        conn.close()
def get_transaction(amount, category, t_type, desc):
    conn = connect_db()
    cur = conn.cursur()
    cur.execute("""" 
            SELECT   transaction_id, amount, category, transaction_type, description, date
            FROM     transactions
            WHERE    user_id = ?
            ORDER BY transaction_id DESC""", (CURRENT_USER_ID,))
    row = cur.fetchall()
    conn.close()
    return rows
