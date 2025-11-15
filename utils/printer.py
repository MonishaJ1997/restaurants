import os

def print_text(text, filename="bill.txt"):
    # Use UTF-8 encoding to handle ₹ symbol
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    try:
        os.startfile(filename, "print")  # Windows print command
    except Exception as e:
        print("Printing failed:", e)

def generate_bill_text(order_id, table_no, items, gst_percent=5):
    """
    Generate bill text with GST.
    items: list of tuples (name, qty, price)
    """
    bill = f"--- BILL ---\nTable: {table_no}\nOrder ID: {order_id}\n\n"
    total = 0
    for item in items:
        name, qty, price = item
        bill += f"{name} x {qty} = ₹{price*qty}\n"
        total += price*qty
    gst_amount = total * gst_percent / 100
    final_total = total + gst_amount
    bill += f"\nSubtotal: ₹{total}\nGST ({gst_percent}%): ₹{gst_amount}\nTotal: ₹{final_total}\n"
    bill += "\nThank you!\n"
    return bill
