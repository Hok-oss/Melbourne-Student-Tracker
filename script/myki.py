import tkinter as tk
from tkinter import messagebox
from database import connect_db
def show_myki_page(parent, user_id):
    def handle_add_card():
        card_name = card_entry.get().strip()
        if not card_name:
            messagebox.showerror("Error", "Please enter a Myki card name.")
            return
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """INSERT INTO myki_cards (user_id, card_name, current_balance)
                VALUES (?, ?, ?)""",
                (user_id, card_name, 0.00)
            )
            conn.commit()
            messagebox.showinfo(
                "Success",
                f"Myki card '{card_name}' added successfully!"
            )
            card_entry.delete(0, tk.END)
            load_myki_cards()
        except Exception as error:
            messagebox.showerror("Database Error", str(error))
        finally:
            conn.close()
    def handle_top_up():
        messagebox.showinfo("Top Up", "Top Up feature is coming soon!")
    tk.Label(
        parent,
        text = "Myki Tracker",
        font = ("Helvetica", 24, "bold"),
        bg = "#f0f2f5",
        fg = "#222",
    ).pack(pady = 20)
    balance_card = tk.Frame(parent, bg = "#2c3e50", padx = 30, pady = 25)
    balance_card.pack(pady = 15, padx = 20, fill = "x")
    tk.Label(
        balance_card,
        text = "$0.00",
        font = ("Helvetica", 30, "bold"),
        bg = "#2c3e50",
        fg = "#1abc9c",
    ).pack(pady = 10)
    tk.Label(
        parent,
        text = "My Saved Myki Cards",
        font = ("Helvetica", 16, "bold"),
        bg = "#f0f2f5",
        fg = "#222"
    ).pack(pady = 15)
    cards_frame = tk.Frame(parent, bg = "#f0f2f5")
    cards_frame.pack(fill = "x", padx = 20)
    tk.Label(
        parent,
        text = "Myki Card Name",
        font = ("Helvetica", 12, "bold"),
        bg = "#f0f2f5",
    ).pack(pady = (20,5))
    card_entry = tk.Entry(parent, font = ("Helvetica", 14), width = 25)
    card_entry.pack(pady = 5, ipady = 5)
    tk.Button(
        parent,
        text = "Add Myki Card",
        command = handle_add_card,
        font = ("Helvetica", 12, "bold"),
        bg = "#1abc9c",
        fg = "black",
        padx = 20,
        pady = 10,
        cursor = "hand2",
    ).pack(pady = 15)
    tk.Button(
        parent,
        text = "Top Up",
        command = handle_top_up,
        font = ("Helvetica", 14, "bold"),
        bg = "#3498db",
        fg = "black",
        padx = 30,
        pady = 10,
        cursor = "hand2",
    ).pack(pady = 5)
    def load_myki_cards():
        for widget in cards_frame.winfo_children():
            widget.destroy()
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """SELECT myki_id, card_name, current_balance 
                FROM myki_cards
                WHERE user_id = ?""",
                (user_id,)
            )
            cards = cur.fetchall()
            if not cards:
                tk.Label(
                    cards_frame,
                    text = "No Myki cards added yet.",
                    font = ("Helvetica", 12),
                    bg = "#f0f2f5",
                    fg = "#777"
                ).pack(pady = 10)
                for card in cards:
                    myki_id, card_name , balance = card
                    card_frame = tk.Frame(
                        cards_frame,
                        bg = "white",
                        padx = 15,
                        pady = 12,
                        highlightbackground = "#ddd",
                        highlightthickness = 1
                    )
                    card_frame.pack(fill = "x", pady = 5)
                    tk.Label(
                        card_frame,
                        text = card_name,
                        font = ("Helvetica", 14, "bold"),
                        bg = "white",
                        fg = "#222"
                    ).pack(anchor = "w")
                    tk.Label(
                        card_frame,
                        text = f"Balance: ${balance:.2f}",
                        font = ("Helvetica", 14),
                        bg = "white",
                        fg = "#16a085"
                    ).pack(anchor = "w")
        except Exception as error:
            messagebox.showerror("Database Error", str(error))
        finally:
            conn.close()


