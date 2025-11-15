import tkinter as tk
from database import fetch

class Dashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant POS Dashboard")
        self.root.geometry("1000x700")
        # Buttons for Kitchen & Reports
        tk.Button(root, text="Kitchen Screen", command=self.open_kitchen).pack(pady=5)
        tk.Button(root, text="Reports", command=self.open_reports).pack(pady=5)

        self.tables_frame = tk.Frame(root)
        self.tables_frame.pack()
        self.load_tables()

    def load_tables(self):
        for widget in self.tables_frame.winfo_children():
            widget.destroy()
        tables = fetch("SELECT id, table_no, status FROM tables")
        for t in tables:
            color = "green" if t[2]=="Available" else ("yellow" if t[2]=="Pending" else "red")
            btn = tk.Button(self.tables_frame, text=f"Table {t[1]}\n{t[2]}", bg=color, width=15, height=5,
                            command=lambda table_id=t[0]: self.open_order(table_id))
            btn.pack(padx=5, pady=5)

    def open_order(self, table_id):
        # ✅ Import inside function to fix circular import
        from views.order_entry import OrderEntry
        order_window = tk.Toplevel(self.root)
        OrderEntry(order_window, table_id)

    def open_kitchen(self):
        from views.kitchen_screen import KitchenScreen
        kitchen_window = tk.Toplevel(self.root)
        KitchenScreen(kitchen_window)

    def open_reports(self):
        from views.reports import Reports
        report_window = tk.Toplevel(self.root)
        Reports(report_window)


