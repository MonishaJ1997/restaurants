import tkinter as tk
from tkinter import messagebox
from database import fetch, execute
from datetime import datetime

class OrderEntry:
    def __init__(self, root, table_id):
        self.root = root
        self.table_id = table_id
        self.root.title(f"Order Entry - Table {table_id}")

        # Frame to show menu items
        self.items_frame = tk.Frame(root)
        self.items_frame.pack(pady=10)

        # Cart to store selected items
        self.cart = []

        # Load menu items from database
        self.load_menu_items()

        # Total label
        self.total_label = tk.Label(root, text="Total: ₹0", font=("Arial", 14))
        self.total_label.pack(pady=5)

        # Generate Bill button
        tk.Button(root, text="Generate Bill", command=self.generate_bill, bg="blue", fg="white", width=20).pack(pady=10)

    def load_menu_items(self):
        """Load menu items from database and create buttons for selection."""
        menu_items = fetch("SELECT id, name, price FROM menu_items")
        for m in menu_items:
            btn = tk.Button(self.items_frame, text=f"{m[1]} - ₹{m[2]}", width=25,
                            command=lambda m=m: self.add_item(m))
            btn.pack(pady=2)

    def add_item(self, menu_item):
        """Add selected item to cart and update total."""
        self.cart.append(menu_item)
        total = sum([i[2] for i in self.cart])
        self.total_label.config(text=f"Total: ₹{total}")

    def generate_bill(self):
        """Save order to database, generate bill, and print."""
        if not self.cart:
            messagebox.showwarning("No Items", "Add items first")
            return

        # Import printer functions here (delayed import)
        from utils.printer import generate_bill_text, print_text

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        total_amount = sum([i[2] for i in self.cart])

        # Insert order into database
        execute("INSERT INTO orders (table_id, status, total, datetime) VALUES (?, ?, ?, ?)",
                (self.table_id, "Paid", total_amount, now))
        order_id = fetch("SELECT last_insert_rowid()")[0][0]

        # Insert order items
        for item in self.cart:
            execute("INSERT INTO order_items (order_id, menu_id, qty, price) VALUES (?, ?, ?, ?)",
                    (order_id, item[0], 1, item[2]))

        # Prepare items for bill text
        bill_items = [(i[1], 1, i[2]) for i in self.cart]  # (name, qty, price)

        # Generate and print bill
        bill_text = generate_bill_text(order_id, self.table_id, bill_items, gst_percent=5)
        print_text(bill_text)

        messagebox.showinfo("Bill Generated", f"Bill for Table {self.table_id} generated!")
        self.root.destroy()
