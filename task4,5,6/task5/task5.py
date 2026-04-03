import tkinter as tk
from tkinter import messagebox

def validate_input(value):
    if value == "":
        messagebox.showerror("Error", "Empty input")
        return None
    try:
        num = float(value)
    except:
        messagebox.showerror("Error", "Invalid number")
        return None
    if num < 0:
        messagebox.showerror("Error", "No negative numbers")
        return None
    return num

def calculate_square(num):
    return num ** 2

def on_click():
    num = validate_input(entry.get())
    if num is None:
        return
    result_label.config(text="Result: " + str(calculate_square(num)))

def clear():
    entry.delete(0, tk.END)
    result_label.config(text="Result:")

root = tk.Tk()

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Calculate", command=on_click).pack()
tk.Button(root, text="Clear", command=clear).pack()

result_label = tk.Label(root, text="Result:")
result_label.pack()

root.mainloop()