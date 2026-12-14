import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from database import connect_db
def show_myki_page(parent, user_id):
    card_lookup = {}
    container = tk.Frame(parent, bg="#f0f2f5")
    container.pack(fill="both", expand=True)
    canvas = tk.Canvas(
        container,
        bg="#f0f2f5",
        highlightthickness=0
    )
    scrollbar = ttk.Scrollbar(
        container,
        orient="vertical",
        command=canvas.yview
    )
    content_frame = tk.Frame(
        canvas,
        bg="#f0f2f5"
    )
    content_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )
    content_window = canvas.create_window(
        (0, 0),
        window=content_frame,
        anchor="nw"
    )
    canvas.bind(
        "<Configure>",
        lambda event: canvas.itemconfig(
            content_window,
            width = event.width
        )
    )
    canvas.configure(
        yscrollcommand=scrollbar.set
    )
    canvas.pack(
        side="left",
        fill="both",
        expand=True
    )
    scrollbar.pack(
        side="right",
        fill="y"
    )
    def get_total_balance():
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """SELECT SUM(current_balance)
                FROM myki_cards
                WHERE user_id = ?""",
                (user_id,)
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
            text=f"${total_balance:.2f}"
        )
    def handle_add_card():
        card_name = card_entry.get().strip()
        if not card_name:
            messagebox.showerror(
                "Error",
                "Please enter a Myki card name."
            )
            return
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """INSERT INTO myki_cards
                (user_id, card_name, current_balance)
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
            load_card_options()
            update_balance_display()
        except Exception as error:
            conn.rollback()
            messagebox.showerror("Database Error", str(error))
        finally:
            conn.close()
    def handle_top_up():
        selected_card = card_dropdown.get()
        raw_amount = top_up_entry.get().strip()
        if not selected_card or not raw_amount:
            messagebox.showerror(
                "Error",
                "Please select a card and enter an amount."
            )
            return
        try:
            amount = float(raw_amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid amount greater than zero."
            )
            return
        myki_id = card_lookup.get(selected_card)
        if myki_id is None:
            messagebox.showerror(
                "Error",
                "Please select a valid Myki card."
            )
            return
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """SELECT card_name FROM myki_cards
                WHERE myki_id = ? AND user_id = ?""",
                (myki_id, user_id)
            )
            row = cur.fetchone()
            if row is None:
                messagebox.showerror(
                    "Error",
                    "Myki card not found."
                )
                return
            card_name = row[0]
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cur.execute(
                """UPDATE myki_cards
                SET current_balance = current_balance + ?
                WHERE myki_id = ? AND user_id = ?""",
                (amount, myki_id, user_id)
            )
            cur.execute(
                """INSERT INTO myki_history
                (myki_id, card_name, amount, activity_type, date)
                VALUES (?, ?, ?, ?, ?)""",
                (myki_id, card_name, amount, "Top Up", now)
            )
            conn.commit()
            messagebox.showinfo(
                "Success",
                f"${amount:.2f} added to {card_name}!"
            )
            top_up_entry.delete(0, tk.END)
            load_myki_cards()
            load_card_options()
            update_balance_display()
            load_myki_history()
        except Exception as error:
            conn.rollback()
            messagebox.showerror("Database Error", str(error))
        finally:
            conn.close()
    def handle_travel_expense():
        selected_card = card_dropdown.get()
        raw_amount = travel_entry.get().strip()
        if not selected_card or not raw_amount:
            messagebox.showerror(
                "Error",
                "Please select a card and enter a travel amount."
            )
            return
        try:
            amount = float(raw_amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid amount greater than zero."
            )
            return
        myki_id = card_lookup.get(selected_card)
        if myki_id is None:
            messagebox.showerror(
                "Error",
                "Please select a valid Myki card."
            )
            return
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """
                SELECT card_name, current_balance
                FROM myki_cards
                WHERE myki_id = ? AND user_id = ?
                """,
                (myki_id, user_id)
            )
            row = cur.fetchone()
            if row is None:
                messagebox.showerror("Error", "Myki card not found.")
                return
            card_name, current_balance = row
            if amount > current_balance:
                messagebox.showerror(
                    "Insufficient Balance",
                    "You do not have enough Myki balance."
                )
                return
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cur.execute(
                """
                UPDATE myki_cards
                SET current_balance = current_balance - ?
                WHERE myki_id = ? AND user_id = ?
                """,
                (amount, myki_id, user_id)
            )
            cur.execute(
                """
                INSERT INTO myki_history
                (myki_id, card_name, amount, activity_type, date)
                VALUES (?, ?, ?, ?, ?)
                """,
                (myki_id, card_name, amount, "Travel", now)
            )
            conn.commit()
            messagebox.showinfo(
                "Success",
                f"${amount:.2f} deducted from {card_name}!"
            )
            travel_entry.delete(0, tk.END)
            load_myki_cards()
            update_balance_display()
            load_myki_history()
        except Exception as error:
            conn.rollback()
            messagebox.showerror("Database Error", str(error))
        finally:
            conn.close()
    def load_card_options():
        card_lookup.clear()
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """SELECT myki_id, card_name
                FROM myki_cards
                WHERE user_id = ?""",
                (user_id,)
            )
            cards = cur.fetchall()
            options = []
            for myki_id, card_name in cards:
                display_name = f"{card_name} (ID: {myki_id})"
                options.append(display_name)
                card_lookup[display_name] = myki_id
            card_dropdown["values"] = options
            if options:
                card_dropdown.current(0)
            else:
                card_dropdown.set("")
        except Exception as error:
            messagebox.showerror("Database Error", str(error))
        finally:
            conn.close()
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
                    text="No Myki cards added yet.",
                    font=("Helvetica", 12),
                    bg="#f0f2f5",
                    fg="#777"
                ).pack(pady=10)
            for myki_id, card_name, balance in cards:
                card_frame = tk.Frame(
                    cards_frame,
                    bg="white",
                    padx=15,
                    pady=12,
                    highlightbackground="#ddd",
                    highlightthickness=1
                )
                card_frame.pack(fill="x", pady=5)
                tk.Label(
                    card_frame,
                    text=card_name,
                    font=("Helvetica", 14, "bold"),
                    bg="white",
                    fg="#222"
                ).pack(anchor="w")
                tk.Label(
                    card_frame,
                    text=f"Balance: ${balance:.2f}",
                    font=("Helvetica", 14),
                    bg="white",
                    fg="#16a085"
                ).pack(anchor="w")
        except Exception as error:
            messagebox.showerror("Database Error", str(error))
        finally:
            conn.close()
    def load_myki_history():
        for widget in history_frame.winfo_children():
            widget.destroy()
        conn = connect_db()
        cur = conn.cursor()
        try:
            cur.execute(
                """SELECT card_name, activity_type, amount, date
                FROM myki_history
                WHERE myki_id IN (
                    SELECT myki_id
                    FROM myki_cards
                    WHERE user_id = ?
                )
                ORDER BY history_id DESC""",
                (user_id,)
            )
            transactions = cur.fetchall()
            if not transactions:
                tk.Label(
                    history_frame,
                    text="No transactions yet.",
                    font=("Helvetica", 12),
                    bg="#f0f2f5",
                    fg="#777"
                ).pack(pady=10)
            for card_name, activity_type, amount, date in transactions:
                transaction_frame = tk.Frame(
                    history_frame,
                    bg="white",
                    padx=15,
                    pady=12,
                    highlightbackground="#ddd",
                    highlightthickness=1
                )
                transaction_frame.pack(fill="x", pady=5)
                tk.Label(
                    transaction_frame,
                    text=card_name,
                    font=("Helvetica", 13, "bold"),
                    bg="white",
                    fg="#222"
                ).pack(anchor="w")
                tk.Label(
                    transaction_frame,
                    text=f"{activity_type} | ${amount:.2f}",
                    font=("Helvetica", 12),
                    bg="white",
                    fg="#16a085"
                ).pack(anchor="w")
                tk.Label(
                    transaction_frame,
                    text=date,
                    font=("Helvetica", 10),
                    bg="white",
                    fg="#777"
                ).pack(anchor="w")
        except Exception as error:
            messagebox.showerror("Database Error", str(error))
        finally:
            conn.close()
    # ---------------- MYKI PAGE UI ----------------
    tk.Label(
        content_frame,
        text="Myki Tracker",
        font=("Helvetica", 24, "bold"),
        bg="#f0f2f5",
        fg="#222"
    ).pack(pady=20)
    balance_card = tk.Frame(
        content_frame,
        bg="#2c3e50",
        padx=30,
        pady=25
    )
    balance_card.pack(pady=15, padx=20, fill="x")
    tk.Label(
        balance_card,
        text="TOTAL MYKI BALANCE",
        font=("Helvetica", 12, "bold"),
        bg="#2c3e50",
        fg="white"
    ).pack()
    balance_label = tk.Label(
        balance_card,
        text="$0.00",
        font=("Helvetica", 30, "bold"),
        bg="#2c3e50",
        fg="#1abc9c"
    )
    balance_label.pack(pady=10)
    tk.Label(
        content_frame,
        text="My Saved Myki Cards",
        font=("Helvetica", 16, "bold"),
        bg="#f0f2f5",
        fg="#222"
    ).pack(pady=15)
    cards_frame = tk.Frame(
        content_frame,
        bg="#f0f2f5"
    )
    cards_frame.pack(fill="x", padx=20)
    tk.Label(
        content_frame,
        text="Myki Card Name",
        font=("Helvetica", 12, "bold"),
        bg="#f0f2f5"
    ).pack(pady=(20, 5))
    card_entry = tk.Entry(
        content_frame,
        font=("Helvetica", 14),
        width=25
    )
    card_entry.pack(pady=5, ipady=5)
    tk.Button(
        content_frame,
        text="Add Myki Card",
        command=handle_add_card,
        font=("Helvetica", 12, "bold"),
        bg="#1abc9c",
        fg="black",
        padx=20,
        pady=10,
        cursor="hand2"
    ).pack(pady=15)
    tk.Label(
        content_frame,
        text="Select Myki Card",
        font=("Helvetica", 12, "bold"),
        bg="#f0f2f5"
    ).pack(pady=(10, 5))
    card_dropdown = ttk.Combobox(
        content_frame,
        font=("Helvetica", 12),
        width=25,
        state="readonly"
    )
    card_dropdown.pack(pady=5)
    tk.Label(
        content_frame,
        text="Top Up Amount ($)",
        font=("Helvetica", 12, "bold"),
        bg="#f0f2f5"
    ).pack(pady=(10, 5))
    top_up_entry = tk.Entry(
        content_frame,
        font=("Helvetica", 14),
        width=25
    )
    top_up_entry.pack(pady=5, ipady=5)
    tk.Button(
        content_frame,
        text="Top Up",
        command=handle_top_up,
        font=("Helvetica", 14, "bold"),
        bg="#3498db",
        fg="black",
        padx=30,
        pady=10,
        cursor="hand2"
    ).pack(pady=15)
    tk.Label(
        content_frame,
        text="Travel Expense Amount ($)",
        font=("Helvetica", 12, "bold"),
        bg="#f0f2f5"
    ).pack(pady=(15, 5))
    travel_entry = tk.Entry(
        content_frame,
        font=("Helvetica", 14),
        width=25
    )
    travel_entry.pack(pady=5, ipady=5)
    tk.Button(
        content_frame,
        text="Deduct Travel Expense",
        command=handle_travel_expense,
        font=("Helvetica", 12, "bold"),
        bg="#e74c3c",
        fg="black",
        padx=20,
        pady=10,
        cursor="hand2"
    ).pack(pady=15)
    tk.Label(
        content_frame,
        text="Myki Transaction History",
        font=("Helvetica", 16, "bold"),
        bg="#f0f2f5",
        fg="#222"
    ).pack(pady=15)
    history_frame = tk.Frame(
        content_frame,
        bg="#f0f2f5"
    )
    history_frame.pack(fill="x", padx=20)
    load_myki_cards()
    load_card_options()
    update_balance_display()
    load_myki_history()
