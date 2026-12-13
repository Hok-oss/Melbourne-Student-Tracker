from datetime import date
import tkinter as tk
from tkinter import messagebox, ttk
from database import connect_db
def add_transaction(user_id, amount, category, transaction_type, description):
    # Insert a new row scoped to user_id so users only see their own data
    sql = """
        INSERT INTO transactions (user_id, amount, category, transaction_type, description, date)
        VALUES (?, ?, ?, ?, ?, ?)
    """
    values = (
        user_id,
        amount,
        category,
        transaction_type,
        description,
        date.today().isoformat(),
    )
    conn = connect_db()
    try:
        cur = conn.cursor()
        cur.execute(sql, values)
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print("Failed to add transaction:", e)
        return False
    finally:
        conn.close()
def get_transactions(user_id):
    # Newest first so recently added items show up at the top of the table
    sql = """
        SELECT transaction_id, amount, category, transaction_type, description, date
        FROM transactions
        WHERE user_id = ?
        ORDER BY transaction_id DESC
    """
    conn = connect_db()
    try:
        cur = conn.cursor()
        cur.execute(sql, (user_id,))
        return cur.fetchall()
    except Exception as e:
        print("Failed to fetch transactions:", e)
        return []
    finally:
        conn.close()
def delete_transaction(user_id, transaction_id):
    # Include user_id in WHERE as a safety check so a user can't delete someone else's row
    sql = "DELETE FROM transactions WHERE transaction_id = ? AND user_id = ?"
    conn = connect_db()
    try:
        cur = conn.cursor()
        cur.execute(sql, (transaction_id, user_id))
        conn.commit()
        return cur.rowcount > 0
    except Exception as e:
        conn.rollback()
        print("Failed to delete transaction:", e)
        return False
    finally:
        conn.close()
def show_expenses_page(parent, user_id):
    bg = "#f0f2f5"
    page = tk.Frame(parent, bg=bg)
    page.pack(fill="both", expand=True)
    tk.Label(
        page,
        text="Expense Tracker",
        font=("Helvetica", 18, "bold"),
        bg=bg,
        fg="#222",
    ).pack(pady=(10, 15))
    # Form inputs
    form = tk.Frame(page, bg=bg)
    form.pack(pady=5)
    tk.Label(form, text="Amount ($):", bg=bg, fg="#222").grid(
        row=0, column=0, sticky="e", padx=8, pady=6
    )
    amount_entry = tk.Entry(form, width=22)
    amount_entry.grid(row=0, column=1, padx=8, pady=6)
    tk.Label(form, text="Category:", bg=bg, fg="#222").grid(
        row=1, column=0, sticky="e", padx=8, pady=6
    )
    categories = [
        "Food",
        "Groceries",
        "Rent",
        "Transport",
        "Shopping",
        "Entertainment",
        "University",
        "Other",
    ]
    category_box = ttk.Combobox(form, values=categories, state="readonly", width=20)
    category_box.grid(row=1, column=1, padx=8, pady=6)
    category_box.set("Food")
    tk.Label(form, text="Type:", bg=bg, fg="#222").grid(
        row=2, column=0, sticky="e", padx=8, pady=6
    )
    type_box = ttk.Combobox(
        form, values=["Expense", "Income"], state="readonly", width=20
    )
    type_box.grid(row=2, column=1, padx=8, pady=6)
    type_box.set("Expense")
    tk.Label(form, text="Description:", bg=bg, fg="#222").grid(
        row=3, column=0, sticky="e", padx=8, pady=6
    )
    desc_entry = tk.Entry(form, width=22)
    desc_entry.grid(row=3, column=1, padx=8, pady=6)
    # Table setup
    columns = ("ID", "Amount", "Category", "Type", "Description", "Date")
    table = ttk.Treeview(page, columns=columns, show="headings", height=10)
    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=110, anchor="center")
    def refresh_table():
        # Clear existing rows before reloading from DB
        for row in table.get_children():
            table.delete(row)

        rows = get_transactions(user_id)
        for t_id, amt, cat, t_type, desc, t_date in rows:
            table.insert(
                "",
                "end",
                values=(t_id, f"${amt:.2f}", cat, t_type, desc or "", t_date),
            )
    def handle_save():
        # Make sure amount is a positive number
        try:
            amount = float(amount_entry.get())
            if amount <= 0:
                messagebox.showerror("Invalid Input", "Amount must be greater than 0.")
                return
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number.")
            return
        category = category_box.get()
        t_type = type_box.get()
        description = desc_entry.get().strip()
        if not category or not t_type:
            messagebox.showerror("Missing Info", "Please pick a category and type.")
            return
        saved = add_transaction(user_id, amount, category, t_type, description)
        if saved:
            amount_entry.delete(0, tk.END)
            desc_entry.delete(0, tk.END)
            refresh_table()
            messagebox.showinfo("Saved", "Transaction added!")
        else:
            messagebox.showerror("Error", "Could not save transaction.")
    def handle_delete():
        selected = table.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Pick a row to delete first.")
            return
        t_id = table.item(selected[0])["values"][0]
        confirmed = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this?"
        )
        if not confirmed:
            return
        deleted = delete_transaction(user_id, t_id)
        if deleted:
            refresh_table()
            messagebox.showinfo("Deleted", "Transaction deleted.")
        else:
            messagebox.showerror("Error", "Could not delete transaction.")
    # Buttons
    btn_frame = tk.Frame(page, bg=bg)
    btn_frame.pack(pady=12)
    tk.Button(
        btn_frame,
        text="Add Transaction",
        bg="#27ae60",
        fg="white",
        font=("Helvetica", 11, "bold"),
        padx=16,
        pady=8,
        cursor="hand2",
        command=handle_save,
    ).pack(side="left", padx=8)
    tk.Button(
        btn_frame,
        text="Delete Selected",
        bg="#e74c3c",
        fg="white",
        font=("Helvetica", 11, "bold"),
        padx=16,
        pady=8,
        cursor="hand2",
        command=handle_delete,
    ).pack(side="left", padx=8)
    table.pack(fill="both", expand=True, padx=15, pady=10)
    refresh_table()