import tkinter as tk
from tkinter import messagebox
from database import create_tables, register_user, login_user
from expenses import show_expenses_page
from myki import show_myki_page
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
    def switch_tab(self, tab_name):
        # Clear current view
        for widget in self.dashboard_area.winfo_children():
            widget.destroy()
        if tab_name == "Expenses":
            show_expenses_page(self.dashboard_area, self.current_user_id)
            return
        if tab_name == "Myki":
            show_myki_page(self.dashboard_area, self.current_user_id)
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
            tk.Label(
                self.dashboard_area,
                text = "Manage your money and Myki expenses in one place.",
                font = ("Helvetica", 15),
                bg = "#f0f2f5",
                fg = "#555"
            ).pack()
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