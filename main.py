import tkinter as tk
from views.dashboard import Dashboard
from database import execute, fetch

# Add sample tables and menu items if empty
if not fetch("SELECT * FROM tables"):
    for i in range(1, 6):
        execute("INSERT INTO tables (table_no) VALUES (?)", (str(i),))
if not fetch("SELECT * FROM menu_items"):
    sample_menu = [("Paneer Butter Masala","Main Course",250),
                   ("Veg Biryani","Main Course",200),
                   ("Coke","Beverages",50),
                   ("Lassi","Beverages",60)]
    for m in sample_menu:
        execute("INSERT INTO menu_items (name, category, price) VALUES (?, ?, ?)", m)

root = tk.Tk()
app = Dashboard(root)
root.mainloop()
