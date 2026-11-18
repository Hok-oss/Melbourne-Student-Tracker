import tkinter as tk
from database import create_tables
class StudentTrackerApp:
    def __init__(self,root):
        self.root = root
        self.root.title("Melbourne Myki & Student Budget Tracker")
        self.root.geometry("1000 x 650")
        self.root.configure(bg = "#f0f2f5")
        # Header
        header = tk.Label(
            root,
            text = "MYKI & STUDENT BUDGET TRACKER",
            font = ("Helvetica", 20 , "bold"),
            bg = "f0f2f5",
            fg = "#222"
        )
        header.pack(pady=(20, 15))