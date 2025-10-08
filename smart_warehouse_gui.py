import tkinter as tk
from tkinter import messagebox, ttk
import pandas as pd
import os

# File name
file_name = "inventory.csv"

# Load or create inventory
if os.path.exists(file_name):
    inventory = pd.read_csv(file_name)
else:
    inventory = pd.DataFrame(columns=["Product_ID", "Name", "Quantity", "Price"])


# Save inventory to CSV
def save_inventory():
    inventory.to_csv(file_name, index=False)


# Add product
def add_product():
    global inventory
    pid = entry_id.get()
    name = entry_name.get()
    quantity = entry_quantity.get()
    price = entry_price.get()

    if not (pid and name and quantity and price):
        messagebox.showerror("Error", "Please fill all fields!")
        return

    new_row = pd.DataFrame([[pid, name, int(quantity), float(price)]], columns=inventory.columns)
    inventory = pd.concat([inventory, new_row], ignore_index=True)
    save_inventory()
    messagebox.showinfo("Success", f"Product '{name}' added successfully!")
    clear_fields()
    load_inventory()


# View inventory in table
def load_inventory():
    for item in tree.get_children():
        tree.delete(item)
    for _, row in inventory.iterrows():
        tree.insert("", "end", values=list(row))


# Search product
def search_product():
    name = entry_search.get()
    if not name:
        messagebox.showerror("Error", "Enter a product name to search.")
        return

    result = inventory[inventory["Name"].str.contains(name, case=False)]
    for item in tree.get_children():
        tree.delete(item)
    for _, row in result.iterrows():
        tree.insert("", "end", values=list(row))


# Remove product
def remove_product():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Error", "Select a product to remove.")
        return

    pid = tree.item(selected_item)["values"][0]
    global inventory
    inventory = inventory[inventory["Product_ID"] != pid]
    save_inventory()
    messagebox.showinfo("Deleted", "Product removed successfully!")
    load_inventory()


# Clear fields
def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_quantity.delete(0, tk.END)
    entry_price.delete(0, tk.END)


# GUI Window
root = tk.Tk()
root.title("Smart Warehouse Inventory System")
root.geometry("750x500")
root.configure(bg="#F4F4F4")

# Title Label
title_label = tk.Label(root, text="📦 Smart Warehouse Inventory System", font=("Arial", 16, "bold"), bg="#F4F4F4")
title_label.pack(pady=10)

# Input Frame
frame_input = tk.Frame(root, bg="#F4F4F4")
frame_input.pack(pady=5)

tk.Label(frame_input, text="Product ID:", bg="#F4F4F4").grid(row=0, column=0, padx=5, pady=5)
entry_id = tk.Entry(frame_input)
entry_id.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Name:", bg="#F4F4F4").grid(row=0, column=2, padx=5, pady=5)
entry_name = tk.Entry(frame_input)
entry_name.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame_input, text="Quantity:", bg="#F4F4F4").grid(row=1, column=0, padx=5, pady=5)
entry_quantity = tk.Entry(frame_input)
entry_quantity.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Price:", bg="#F4F4F4").grid(row=1, column=2, padx=5, pady=5)
entry_price = tk.Entry(frame_input)
entry_price.grid(row=1, column=3, padx=5, pady=5)

# Buttons
frame_buttons = tk.Frame(root, bg="#F4F4F4")
frame_buttons.pack(pady=10)

tk.Button(frame_buttons, text="Add Product", command=add_product, bg="#4CAF50", fg="white", width=15).grid(row=0, column=0, padx=5)
tk.Button(frame_buttons, text="View All", command=load_inventory, bg="#2196F3", fg="white", width=15).grid(row=0, column=1, padx=5)
tk.Button(frame_buttons, text="Search", command=search_product, bg="#FFC107", fg="black", width=15).grid(row=0, column=2, padx=5)
tk.Button(frame_buttons, text="Remove", command=remove_product, bg="#F44336", fg="white", width=15).grid(row=0, column=3, padx=5)

# Search Entry
entry_search = tk.Entry(root, width=30)
entry_search.pack(pady=5)

# Inventory Table
columns = ("Product_ID", "Name", "Quantity", "Price")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)
tree.pack(pady=10)

# Load Data Initially
load_inventory()

root.mainloop()
