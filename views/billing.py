import tkinter as tk
from tkinter import messagebox
from database import fetch, execute
from utils.printer import generate_bill_text, print_text

class Billing:
    def __init__(self, root, table_id):
        self.root = root
        self.table_id = table_id
        self.root.title(f"Billing - Table {table_id}")
        self.load_order()
        tk.Button(root, text="Print Bill", command=self.print_bill).pack(pady=10)

    def load_order(self):
        orders = fetch("SELECT id FROM orders WHERE table_id=? AND status='Served'", (self.table_id,))
        if not orders:
            tk.Label(self.root, text="No served orders for billing").pack()
            self.order_id = None
            return
        self.order_id = orders[0][0]
        self.items = fetch(
            """SELECT m.name, oi.qty, m.price 
               FROM order_items oi 
               JOIN menu_items m ON oi.menu_id=m.id 
               WHERE oi.order_id=?""", (self.order_id,))
        for i in self.items:
            tk.Label(self.root, text=f"{i[0]} x {i[1]} = ₹{i[2]*i[1]}").pack()

    def print_bill(self):
        if not self.order_id:
            messagebox.showwarning("No Order", "Nothing to print")
            return
        bill_text = generate_bill_text(self.order_id, self.table_id, self.items, gst_percent=5)
        print_text(bill_text)
        execute("UPDATE orders SET status='Paid' WHERE id=?", (self.order_id,))
        messagebox.showinfo("Success", "Bill Printed & Paid")
        self.root.destroy()
