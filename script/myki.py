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
    title = tk.Label(
        parent,
        text = "Myki Tracker",
        font = ("Helvetica", 24, "bold"),
        bg = "#f0f2f5",
        fg = "#222",
    )
    title.pack(pady = 20)
    balance_frame = tk.Frame(
        parent, 
        bg = "#2c3e50",
        padx = 30,
        pady = 25
    )
    balance_frame.pack(pady = 15, padx = 20, fill = "x")
    tk.Label(
        balance_frame,
        text = "Current Myki Balance",
        font = ("Helvetica", 15),
        bg = "#2c3e50",
        fg = "white"
    ).pack()
    tk.Label(
        parent,
        text = "Myki Card Name",
        font = ("Helvetica", 14, "bold"),
        bg = "#f0f2f5",
    ).pack(pady = (20,5))
    card_entry = tk.Entry(parent, font = ("Helvetica", 14), width = 25)
    card_entry.pack(pady = 5, ipady = 5)
    tk.Button(
        parent,
        text = "Add Myki Card",
        command = add_myki_card,
    )