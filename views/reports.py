import tkinter as tk
from database import fetch

class Reports:
    def __init__(self, root):
        self.root = root
        self.root.title("Sales Reports")
        tk.Button(root, text="Daily Report", command=self.daily_report).pack(pady=5)
        tk.Button(root, text="Monthly Report", command=self.monthly_report).pack(pady=5)
        self.text_area = tk.Text(root, width=50, height=20)
        self.text_area.pack()

    def daily_report(self):
        orders = fetch("SELECT datetime, total FROM orders WHERE status='Paid'")
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, "--- Daily Report ---\n")
        for o in orders:
            self.text_area.insert(tk.END, f"{o[0]} - ₹{o[1]}\n")

    def monthly_report(self):
        orders = fetch("SELECT datetime, total FROM orders WHERE status='Paid'")
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, "--- Monthly Report ---\n")
        for o in orders:
            self.text_area.insert(tk.END, f"{o[0]} - ₹{o[1]}\n")
