import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from database import connect_db


def show_myki_page(parent, user_id):
    # Store Myki card names and IDs
    card_lookup = {}
    def handle_add_card():
        card_name = card_entry.get().strip()
        if not card_name:
            messagebox.showerror("Error", "Please enter a MYKI card name.")
            return
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """INSERT INTO myki_cards (user_id, card_name, current_balance) 
                VALUES (?,?,?)""",
                (user_id, card_name, 0.00) 
            )
            conn.commit()
            messagebox.showinfo(
                "Success",
                f"Myki card '{card_name}' added successfully!"
            )
            card_entry.delete(0, tk.END)
            load_myki_cards()
            load_card_options()
        except Exception as error:
            conn.rollback()
            messagebox.showerror("Database Error", str(error))
        finally:
            conn.close()