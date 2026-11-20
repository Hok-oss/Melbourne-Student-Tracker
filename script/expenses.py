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
                    VALUES (?, ?, ?, ?, ?, ?)""", (CURRENT_USER_ID, amount, category, t_type, desc, date.today().isoformat()))
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print("DB error:", e)
        return False
    finally:
        conn.close()
def get_transactions():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""" 
            SELECT   transaction_id, amount, category, transaction_type, description, date
            FROM     transactions
            WHERE    user_id = ?
            ORDER BY transaction_id DESC""", (CURRENT_USER_ID,))
    rows = cur.fetchall()
    conn.close()
    return rows
def delete_transaction(t_id):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("Delete from transactions where transaction_id = ? AND user_id = ?", (t_id, CURRENT_USER_ID))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted
def show_expenses_page(parent):
    page = tk.Frame(parent, bg = "#f0f2f5")
    page.pack(fill = "both", expand = True)
    tk.Label(page, 
             text = "Expense Tracker", font = ("Helvetica", 18, "bold"),
             bg = "#f0f2f5",
             fg = "#222").pack(pady = (10,15))
    # Input Form
    form = tk.Frame(page, bg = "#f0f2f5")
    form.pack(pady = 5)
    tk.Label(form, 
             text = "Amount ($):", 
             bg = "#f0f2f5",
             fg = "#222").grid(row = 0, column = 0, sticky = "e", padx = 8, pady =6)
    amount_entry = tk.Entry(form, width = 22)
    amount_entry.grid(row = 0, column = 1, padx = 8, pady = 6)
    tk.Label(form,
             text = "Category: ",
             bg = "#f0f2f5",
             fg = "#222").grid(row = 1, column = 0, sticky = "e", padx = 8, pady = 6)
    categories = ["Food", "Groceries", "Rent", "Transport", "Shopping", "Entertainment", "University", "Other"]
    category_box = ttk.Combobox(form, values = categories, state = "readonly", width = 20)
    category_box.grid(row = 1, column = 1, padx = 8, pady = 6)
    category_box.set("Food")
    tk.Label(form,
             text = "Type:",
             bg = "#f0f2f5",
             fg = "#222").grid(row = 2, column = 0, sticky = "e", padx = 8, pady = 6)
    type_box = ttk.Combobox(form, values = ["Expense", "Income"], state = "readonly", width = 20)
    type_box.grid(row = 2, column = 1, padx = 6, pady = 6)
    type_box.set("Expense")
    tk.Label(form,
             text = "Description",
             bg = "#f0f2f5",
             fg = "#222").grid(row = 2, column = 0, sticky = "e", padx = 8, pady = 6)
    desc_entry = tk.Entry(form, width = 22)
    desc_entry.grid(row = 3, column = 1, padx = 8, pady = 6)
    # Action Buttons
    btn_frame = tk.Frame(page, bg = "#f0f2f5")
    btn_frame.pack(pady = 12)
    add_btn = tk.Label(btn_frame, 
                       text = "Add Transaction", 
                       bg = "#27ae60",
                       fg = "white",
                       font = ("Helvetica", 11, "bold"),
                       padx = 16,
                       pady = 8,
                       cursor = "hand2")
    add_btn.pack(side = "left", padx = 8)
    del_btn = tk.Label(btn_frame, text = "Delete Selected",
                       bg = "#e74c3c",
                       fg = "white",
                       font = ("Helvetica", 11, "bold"),
                       padx = 16,
                       pady = 8,
                       cursor = "hand2")
    del_btn.pack(side = "left", padx = 8)
    # History Table
    cols = ("ID", "Amount", "Category", "Type", "Description", "Date")
    table = ttk.Treeview(page, columns = cols, show = "headings", height = 10)
    for col in cols:
        table.heading(col, text = col)
        table.column(col, width = 110, anchor = "center")
    table.pack(fill = "both", expand = True, padx = 15, pady = 10)
    def refresh_table():
        for row in table.get_children():
            table.delete(row)
        for t_id, amt, cat, t_type, desc, t_date in get_transactions():
            table.insert("", "end", values = (t_id, f"${amt:.2f}", cat, t_type, desc, t_date))
    def handle_save(event = None):
        try:
            amount = float(amount_entry.get())
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Enter a valid amount greater than 0.")
            return
        if add_transaction(amount, category_box.get(), type_box.get(), desc_entry.get().strip()):
            amount_entry.delete(0, tk.END)
            desc_entry.delete(0, tk.END)
            refresh_table()
        else:
            messagebox.showerror("Error", "Failed to save transaction.")
    def handle_delete(event = None):
        selected = table.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Select a row to delete first.")
            return
        t_id = table.item(selected[0])["values"][0]
        if messagebox.askyesno("Confirm", "Delete this transaction?"):
            if delete_transaction(t_id):
                refresh_table()
    add_btn.bind("<Button-1>", handle_save)
    del_btn.bind("<Button-1>", handle_delete)
    refresh_table()           