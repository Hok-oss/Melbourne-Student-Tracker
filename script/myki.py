import tkinter as tk
from tkinter import messagebox
def show_myki_page(parent, user_id):
    def handle_add_card():
        card_name = card_entry.get().strip()
        if not card_name:
            messagebox.showerror("Error", "Please enter a Myki card name.")
            return
        messagebox.showinfo("Success", f"Myki card '{card_name}' added successfully!")
        card_entry.delete(0, tk.END)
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
