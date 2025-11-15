import tkinter as tk
from database import fetch, execute

class KitchenScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Kitchen Screen - Live Orders")
        self.refresh_frame = tk.Frame(root)
        self.refresh_frame.pack()
        self.load_orders()
        tk.Button(root, text="Refresh", command=self.load_orders).pack(pady=5)

    def load_orders(self):
        for widget in self.refresh_frame.winfo_children():
            widget.destroy()
        orders = fetch("SELECT id, table_id, status FROM orders WHERE status='Pending'")
        for o in orders:
            text = f"Order {o[0]} - Table {o[1]} - {o[2]}"
            btn = tk.Button(self.refresh_frame, text=text,
                            command=lambda oid=o[0]: self.mark_served(oid))
            btn.pack(pady=2)

    def mark_served(self, order_id):
        execute("UPDATE orders SET status='Served' WHERE id=?", (order_id,))
        self.load_orders()
