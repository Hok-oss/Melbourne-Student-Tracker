import tkinter as tk
from tkinter import messagebox, ttk
from database import create_tables, register_user, login_user, connect_db
from expenses import show_expenses_page
from myki import show_myki_page
from reports import show_reports_page
from budget import show_budget_page
from dashboard import show_dashboard_page
class StudentTrackerApp:
    def __init__(self,root):
        self.root = root
        self.root.title("Melbourne Myki & Student Budget Tracker")
        self.root.geometry("1000x650")
        self.root.configure(bg = "#f0f2f5")
        self.main_area = tk.Frame(root, bg = "#f0f2f5")
        self.main_area.pack(fill = "both", expand = True, padx = 20, pady = 20)
        self.show_welcome_page()
    def show_welcome_page(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()
        tk.Label(
            self.main_area,
            text = "Welcome to Melbourne Student Tracker",
            font = ("Helvetica", 26, "bold"),
            bg = "#f0f2f5",
            fg = "#222"
        ).pack(pady = (40,10))
        tk.Label(
            self.main_area,
            text = "Sign in or create an account to track your expenses and Myki.",
            font = ("Helvetica", 15),
            bg = "#f0f2f5",
            fg = "#555",
        ).pack(pady = (0,25))
        btn_frame = tk.Frame(self.main_area, bg = "#f0f2f5")
        btn_frame.pack()
        tk.Button(
            btn_frame,
            text = "Register",
            command = self.open_register_view,
            font = ("Helvetica", 18, "bold"),
            bg = "#1abc9c",
            fg = "blue",
            padx = 30,
            pady = 10,
            cursor = "hand2",
        ).pack(side = "left", padx = 10)
        tk.Button(
            btn_frame,
            text = "Login",
            command = self.open_login_view,
            font = ("Helvetica", 18, "bold"),
            bg = "#3498db",
            fg = "blue",
            padx = 30,
            pady = 10,
            cursor = "hand2",
        ).pack(side = "left", padx = 10)
    def show_dashboard(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()
        # Header
        header = tk.Label(
            self.main_area,
            text = "MYKI & STUDENT BUDGET TRACKER",
            font = ("Helvetica", 20 , "bold"),
            bg = "#f0f2f5",
            fg = "#222"
        )
        header.pack(pady=(20, 15))
        # Top nav bar
        self.navbar = tk.Frame(self.main_area, bg = "#2c3e50")
        self.navbar.pack(fill = "x", padx = 20)
        self.dashboard_area = tk.Frame(self.main_area, bg = "#f0f2f5")
        self.dashboard_area.pack(fill = "both", expand = True , padx = 20, pady = 20)
        tabs = ["Dashboard", "Expenses", "Myki", "Budget", "Reports"]
        for tab in tabs:
            btn = tk.Button(
                self.navbar,
                text = tab,
                command = lambda t=tab:self.switch_tab(t),
                font = ("Helvetica", 13, "bold"),
                bg = "#34495e",
                fg = "black",
                activebackground = "#1abc9c",
                bd = 0,
                padx = 18,
                pady = 10,
                cursor = "hand2"
            )
            btn.pack(side = "left", padx = 4, pady = 8)
        self.switch_tab("Dashboard")
    def show_dashboard_summary(self):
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
            """, (self.current_user_id,))
            total_income, total_expenses = cur.fetchone()
            cur.execute("""
                SELECT COALESCE(SUM(current_balance), 0)
                FROM myki_cards
                WHERE user_id = ?
            """, (self.current_user_id,))
            myki_balance = cur.fetchone()[0]
            cur.execute("""
                SELECT date, category, transaction_type, amount
                FROM transactions
                WHERE user_id = ?
                ORDER BY transaction_id DESC
                LIMIT 5
            """, (self.current_user_id,))
            recent_transactions = cur.fetchall()
        finally:
            conn.close()
        remaining_balance = total_income - total_expenses
        # Dashboard title
        tk.Label(
            self.dashboard_area,
            text="Financial Overview",
            font=("Helvetica", 20, "bold"),
            bg="#f0f2f5",
            fg="#222"
        ).pack(pady=(5, 20))
        # Summary cards
        cards_frame = tk.Frame(self.dashboard_area, bg="#f0f2f5")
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
            card.pack(side="left", fill="both", expand=True, padx=5)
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
        # Recent transactions
        tk.Label(
            self.dashboard_area,
            text="Recent Transactions",
            font=("Helvetica", 16, "bold"),
            bg="#f0f2f5",
            fg="#222"
        ).pack(anchor="w", pady=(25, 10))
        columns = ("Date", "Category", "Type", "Amount")
        recent_table = ttk.Treeview(
            self.dashboard_area,
            columns=columns,
            show="headings",
            height=5
        )
        for col in columns:
            recent_table.heading(col, text=col)
            recent_table.column(col, width=150, anchor="center")
        recent_table.pack(fill="x", padx=5)
        for t_date, category, t_type, amount in recent_transactions:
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
                self.dashboard_area,
                text="No transactions yet. Start by adding your first income or expense!",
                font=("Helvetica", 11),
                bg="#f0f2f5",
                fg="#777"
            ).pack(pady=10)

    def switch_tab(self, tab_name):
        for widget in self.dashboard_area.winfo_children():
            widget.destroy()
        if tab_name == "Dashboard":
            show_dashboard_page(
                self.dashboard_area,
                self.current_user_id
            )
        elif tab_name == "Expenses":
            show_expenses_page(
                self.dashboard_area,
                self.current_user_id
            )
        elif tab_name == "Myki":
            show_myki_page(
                self.dashboard_area,
                self.current_user_id
            )
        elif tab_name == "Budget":
            show_budget_page(
                self.dashboard_area,
                self.current_user_id
            )
        elif tab_name == "Reports":
            show_reports_page(
                self.dashboard_area,
                self.current_user_id
            )
        return
        titles = {
            "Dashboard": "Welcome to your Dashboard",
            "Expenses": "Expense Tracker",
            "Myki": "Myki Tracker",
            "Budget": "Budget Planner",
            "Reports": "Financial Reports",
        }
        tk.Label(
            self.dashboard_area,
            text = titles.get(tab_name, tab_name),
            font = ("Helvetica", 20, "bold"),
            bg = "#f0f2f5",
            fg = "#222"
        ).pack(pady = 25)
        if tab_name == "Dashboard":
            self.show_dashboard_summary()
    def open_register_view(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()
        print("Register clicked")
        tk.Label(
            self.main_area,
            text = "Username: ").pack()
        self.username_entry = tk.Entry(self.main_area)
        self.username_entry.pack()
        tk.Label(
            self.main_area,
            text = "Email:").pack()
        self.email_entry = tk.Entry(self.main_area)
        self.email_entry.pack()
        tk.Label(
            self.main_area, 
            text = "Password:").pack()
        self.password_entry = tk.Entry(self.main_area, show = "*")
        self.password_entry.pack()
        tk.Label(
            self.main_area,
            text = "Confirm Password:"
        ).pack()
        self.confirm_password_entry = tk.Entry(
            self.main_area,
            show = "*"
        )
        self.confirm_password_entry.pack()
        tk.Button(
            self.main_area,
            text = "Create Account",
            command = self.register_account
        ).pack(pady = 15)
        tk.Button(
            self.main_area,
            text="Back",
            command=self.show_welcome_page
        ).pack(pady=10)
    def register_account(self):
        username = self.username_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        if password != confirm_password:
            messagebox.showerror(
                "Registration Error",
                "Passwords do not match."
            )
            return
        success, message = register_user(username, email, password)
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Registration Error", message)
    def open_login_view(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()
        tk.Label(
            self.main_area,
            text = "Student Login",
            font = ("Helvetica", 22, "bold"),
            bg = "#f0f2f5",
            fg = "#222",
        ).pack(pady = (40,20))
        tk.Label(
            self.main_area,
            text = "Email",
            font = ("Helvetica", 15, "bold"),
            bg = "#f0f2f5",
            fg = "#333",
        ).pack()
        self.login_email_entry = tk.Entry(self.main_area, font = ("Helvetica", 15), width = 30)
        self.login_email_entry.pack(pady = (4, 14), ipady = 4)
        tk.Label(
            self.main_area,
            text = "Password",
            font = ("Helvetica", 15, "bold"),
            bg = "#f0f2f5",
            fg = "#333",
        ).pack()
        self.login_password_entry = tk.Entry(self.main_area,font = ("Helvetica", 15), width = 30, show = "*",)
        self.login_password_entry.pack(pady = (4,20), ipady = 4)
        tk.Button(
            self.main_area,
            text = "Login",
            command = self.submit_login,
            font = ("Helvetica", 15, "bold"),
            bg = "#3498db",
            fg = "blue",
            padx = 28,
            pady = 8,
            cursor = "hand2",
        ).pack()
        tk.Button(
            self.main_area,
            text = "Back",
            command = self.show_welcome_page,
            font = ("Helvetica", 13),
            bg = "#f0f2f5",
            fg = "#555",
            bd = 0,
            cursor = "hand2",
        ).pack(pady = (12,0))
    def submit_login(self):
        email = self.login_email_entry.get()
        password = self.login_password_entry.get()
        success , message, user_id = login_user(email, password)
        if success:
            self.current_user_id = user_id
            messagebox.showinfo("Login Successful", message)
            self.show_dashboard()
        else:
            messagebox.showerror("Login Failed", message)
if __name__ == "__main__":
    create_tables()
    root = tk.Tk()
    app = StudentTrackerApp(root)
    root.mainloop() 