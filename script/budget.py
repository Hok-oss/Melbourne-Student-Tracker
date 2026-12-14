import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
import sqlite3
from datetime import datetime
from database import connect_db
from budget import show_budget_page
def add_budget(user_id, category, budget_amount, period):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT budget_id
            FROM budgets
            WHERE user_id = ?
            AND category = ?
            AND period = ?
        """, (user_id, category, period))
        existing_budget = cur.fetchone()
        if existing_budget:
            return False, "A budget for this category already exists."
        cur.execute("""
            INSERT INTO budgets (
                user_id,
                category,
                budget_amount,
                period
            )
            VALUES (?, ?, ?, ?)
        """, (user_id, category, budget_amount, period))
        conn.commit()
        return True, "Budget added successfully!"
    except sqlite3.Error as error:
        conn.rollback()
        return False, f"Database error: {error}"
    finally:
        conn.close()
def get_budgets(user_id, period):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT budget_id, category, budget_amount
            FROM budgets
            WHERE user_id = ?
            AND period = ?
            ORDER BY category
        """, (user_id, period))
        budgets = cur.fetchall()
        return budgets
    except sqlite3.Error as error:
        print("Error retrieving budgets:", error)
        return []
    finally:
        conn.close()
def get_actual_spending(user_id, category, period):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT COALESCE(SUM(amount), 0)
            FROM transactions
            WHERE user_id = ?
            AND category = ?
            AND transaction_type = 'Expense'
            AND substr(date, 1, 7) = ?
        """, (user_id, category, period))
        result = cur.fetchone()
        return float(result[0] or 0)
    except sqlite3.Error as error:
        print("Error calculating spending:", error)
        return 0.0
    finally:
        conn.close()
def update_budget(user_id, budget_id, budget_amount):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            UPDATE budgets
            SET budget_amount = ?
            WHERE budget_id = ?
            AND user_id = ?
        """, (budget_amount, budget_id, user_id))
        conn.commit()
        if cur.rowcount > 0:
            return True, "Budget updated successfully!"
        return False, "Budget could not be found."
    except sqlite3.Error as error:
        conn.rollback()
        return False, f"Database error: {error}"
    finally:
        conn.close()
def delete_budget(user_id, budget_id):
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            DELETE FROM budgets
            WHERE budget_id = ?
            AND user_id = ?
        """, (budget_id, user_id))
        conn.commit()
        return cur.rowcount > 0
    except sqlite3.Error as error:
        conn.rollback()
        print("Error deleting budget:", error)
        return False
    finally:
        conn.close()
def show_budget_page(parent, user_id):
    for widget in parent.winfo_children():
        widget.destroy()
    main_frame = tk.Frame(parent, bg="#f0f2f5")
    main_frame.pack(fill="both", expand=True, padx=20, pady=15)
    current_period = datetime.today().strftime("%Y-%m")
    period_var = tk.StringVar(value=current_period)
    categories = [
        "Food",
        "Groceries",
        "Rent",
        "Transport",
        "Shopping",
        "Entertainment",
        "University",
        "Other"
    ]
    title_label = tk.Label(
        main_frame,
        text="Monthly Budget Planner",
        font=("Arial", 22, "bold"),
        bg="#f0f2f5",
        fg="#2c3e50"
    )
    title_label.pack(anchor="w", pady=(0, 5))
    subtitle = tk.Label(
        main_frame,
        text="Manage your monthly spending limits and track your expenses.",
        font=("Arial", 10),
        bg="#f0f2f5",
        fg="#7f8c8d"
    )
    subtitle.pack(anchor="w", pady=(0, 15))
    summary_frame = tk.Frame(main_frame, bg="#f0f2f5")
    summary_frame.pack(fill="x", pady=10)
    def create_summary_card(parent, title, color):
        card = tk.Frame(
            parent,
            bg="white",
            highlightbackground="#dfe4ea",
            highlightthickness=1
        )
        card.pack(side="left", fill="both", expand=True, padx=5)
        tk.Label(
            card,
            text=title,
            font=("Arial", 10),
            bg="white",
            fg="#7f8c8d"
        ).pack(anchor="w", padx=12, pady=(10, 3))
        value_label = tk.Label(
            card,
            text="$0.00",
            font=("Arial", 18, "bold"),
            bg="white",
            fg=color
        )
        value_label.pack(anchor="w", padx=12, pady=(0, 10))
        return value_label
    total_budget_label = create_summary_card(
        summary_frame, "Total Budget", "#2980b9"
    )
    total_spent_label = create_summary_card(
        summary_frame, "Total Spent", "#e67e22"
    )
    remaining_label = create_summary_card(
        summary_frame, "Remaining", "#27ae60"
    )
    form_frame = tk.LabelFrame(
        main_frame,
        text="Add Monthly Budget",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#2c3e50",
        padx=12,
        pady=10
    )
    form_frame.pack(fill="x", pady=12)
    tk.Label(
        form_frame,
        text="Category:",
        bg="white"
    ).grid(row=0, column=0, padx=5, pady=8, sticky="w")
    category_var = tk.StringVar()
    category_box = ttk.Combobox(
        form_frame,
        textvariable=category_var,
        values=categories,
        state="readonly",
        width=18
    )
    category_box.grid(row=0, column=1, padx=5, pady=8)
    tk.Label(
        form_frame,
        text="Budget Amount ($):",
        bg="white"
    ).grid(row=0, column=2, padx=5, pady=8, sticky="w")
    amount_entry = tk.Entry(
        form_frame,
        width=15,
        font=("Arial", 10)
    )
    amount_entry.grid(row=0, column=3, padx=5, pady=8)
    tk.Label(
        form_frame,
        text="Month (YYYY-MM):",
        bg="white"
    ).grid(row=0, column=4, padx=5, pady=8, sticky="w")
    period_entry = tk.Entry(
        form_frame,
        textvariable=period_var,
        width=12,
        font=("Arial", 10)
    )
    period_entry.grid(row=0, column=5, padx=5, pady=8)
    table_frame = tk.LabelFrame(
        main_frame,
        text="Your Monthly Budgets",
        font=("Arial", 11, "bold"),
        bg="white",
        padx=10,
        pady=10
    )
    table_frame.pack(fill="both", expand=True, pady=10)
    columns = (
        "ID",
        "Category",
        "Budget",
        "Spent",
        "Remaining",
        "Progress"
    )
    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=8
    )
    tree.heading("ID", text="ID")
    tree.heading("Category", text="Category")
    tree.heading("Budget", text="Budget Limit")
    tree.heading("Spent", text="Actual Spent")
    tree.heading("Remaining", text="Remaining")
    tree.heading("Progress", text="Used (%)")

    tree.column("ID", width=45, anchor="center")
    tree.column("Category", width=130, anchor="center")
    tree.column("Budget", width=110, anchor="center")
    tree.column("Spent", width=110, anchor="center")
    tree.column("Remaining", width=110, anchor="center")
    tree.column("Progress", width=90, anchor="center")

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview
    )
    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    progress_frame = tk.LabelFrame(
        main_frame,
        text="Selected Budget Progress",
        font=("Arial", 10, "bold"),
        bg="white",
        padx=12,
        pady=8
    )
    progress_frame.pack(fill="x", pady=5)
    progress_text = tk.Label(
        progress_frame,
        text="Select a budget to view its progress.",
        font=("Arial", 10),
        bg="white",
        fg="#34495e"
    )
    progress_text.pack(anchor="w")
    progress_bar = ttk.Progressbar(
        progress_frame,
        orient="horizontal",
        length=400,
        mode="determinate",
        maximum=100
    )
    progress_bar.pack(fill="x", pady=8)
    def refresh_budgets():
        selected_period = period_var.get().strip()
        try:
            datetime.strptime(selected_period, "%Y-%m")
        except ValueError:
            messagebox.showerror(
                "Invalid Month",
                "Please enter the month in YYYY-MM format."
            )
            return
        for item in tree.get_children():
            tree.delete(item)
        budgets = get_budgets(user_id, selected_period)
        total_budget = 0
        total_spent = 0
        for budget in budgets:
            budget_id = budget[0]
            category = budget[1]
            budget_amount = float(budget[2])
            actual_spending = get_actual_spending(
                user_id,
                category,
                selected_period
            )
            remaining = budget_amount - actual_spending
            if budget_amount > 0:
                progress = (actual_spending / budget_amount) * 100
            else:
                progress = 0
            total_budget += budget_amount
            total_spent += actual_spending
            tree.insert(
                "",
                "end",
                values=(
                    budget_id,
                    category,
                    f"${budget_amount:.2f}",
                    f"${actual_spending:.2f}",
                    f"${remaining:.2f}",
                    f"{progress:.1f}%"
                )
            )
        total_remaining = total_budget - total_spent
        total_budget_label.config(
            text=f"${total_budget:.2f}"
        )
        total_spent_label.config(
            text=f"${total_spent:.2f}"
        )
        remaining_label.config(
            text=f"${total_remaining:.2f}",
            fg="#27ae60" if total_remaining >= 0 else "#e74c3c"
        )
        progress_text.config(
            text="Select a budget to view its progress."
        )
        progress_bar["value"] = 0
    def handle_add_budget():
        category = category_var.get().strip()
        amount_text = amount_entry.get().strip()
        period = period_var.get().strip()
        if not category:
            messagebox.showwarning(
                "Missing Category",
                "Please select a budget category."
            )
            return
        try:
            budget_amount = float(amount_text)
            if budget_amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Amount",
                "Please enter a valid amount greater than zero."
            )
            return
        try:
            datetime.strptime(period, "%Y-%m")
        except ValueError:
            messagebox.showerror(
                "Invalid Month",
                "Please use the format YYYY-MM."
            )
            return
        success, message = add_budget(
            user_id,
            category,
            budget_amount,
            period
        )
        if success:
            messagebox.showinfo("Success", message)
            amount_entry.delete(0, tk.END)
            category_box.set("")
            refresh_budgets()
        else:
            messagebox.showerror("Error", message)
    def handle_edit_budget():
        selected_item = tree.selection()
        if not selected_item:
            messagebox.showwarning(
                "No Selection",
                "Please select a budget to edit."
            )
            return
        item = tree.item(selected_item[0])
        budget_id = int(item["values"][0])
        old_amount = item["values"][2].replace("$", "")
        new_amount = simpledialog.askfloat(
            "Edit Budget",
            "Enter the new budget amount:",
            initialvalue=float(old_amount),
            minvalue=0.01,
            parent=main_frame
        )
        if new_amount is None:
            return
        success, message = update_budget(
            user_id,
            budget_id,
            new_amount
        )
        if success:
            messagebox.showinfo("Success", message)
            refresh_budgets()
        else:
            messagebox.showerror("Error", message)
    def handle_delete_budget():
        selected_item = tree.selection()
        if not selected_item:
            messagebox.showwarning(
                "No Selection",
                "Please select a budget to delete."
            )
            return
        item = tree.item(selected_item[0])
        budget_id = int(item["values"][0])
        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this budget?"
        )
        if confirm:
            success = delete_budget(user_id, budget_id)
            if success:
                messagebox.showinfo(
                    "Success",
                    "Budget deleted successfully!"
                )
                refresh_budgets()
            else:
                messagebox.showerror(
                    "Error",
                    "Could not delete this budget."
                )
    def show_selected_progress(event):
        selected_item = tree.selection()
        if not selected_item:
            return
        item = tree.item(selected_item[0])
        values = item["values"]
        category = values[1]
        budget_amount = float(
            values[2].replace("$", "")
        )
        actual_spending = float(
            values[3].replace("$", "")
        )
        if budget_amount > 0:
            progress = (actual_spending / budget_amount) * 100
        else:
            progress = 0
        progress_bar["value"] = min(progress, 100)
        progress_text.config(
            text=(
                f"{category}: ${actual_spending:.2f} spent "
                f"out of ${budget_amount:.2f} "
                f"({progress:.1f}% used)"
            )
        )
        if progress >= 100:
            progress_text.config(fg="#e74c3c")
        elif progress >= 80:
            progress_text.config(fg="#e67e22")
        else:
            progress_text.config(fg="#27ae60")
    tree.bind(
        "<<TreeviewSelect>>",
        show_selected_progress
    )
    button_frame = tk.Frame(
        main_frame,
        bg="#f0f2f5"
    )
    button_frame.pack(fill="x", pady=8)
    tk.Button(
        button_frame,
        text="Add Budget",
        command=handle_add_budget,
        bg="#27ae60",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=12
    ).pack(side="left", padx=5)
    tk.Button(
        button_frame,
        text="Edit Budget",
        command=handle_edit_budget,
        bg="#3498db",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=12
    ).pack(side="left", padx=5)
    tk.Button(
        button_frame,
        text="Delete Budget",
        command=handle_delete_budget,
        bg="#e74c3c",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=12
    ).pack(side="left", padx=5)
    tk.Button(
        button_frame,
        text="Refresh",
        command=refresh_budgets,
        bg="#34495e",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=12
    ).pack(side="left", padx=5)
    refresh_budgets()
