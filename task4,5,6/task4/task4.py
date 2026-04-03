import tkinter as tk
from tkinter import messagebox

def calculate_square():
    value = entry.get().strip()

    if value == "":
        messagebox.showerror("Error", "Input field is empty!")
        return

    try:
        number = float(value)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")
        return

    if number < 0:
        messagebox.showerror("Error", "Negative numbers are not allowed!")
        return

    result = number ** 2
    result_label.config(text=f"Result: {result}", fg="green")

def clear_fields():
    entry.delete(0, tk.END)
    result_label.config(text="Result:", fg="black")
    button.config(state="disabled")

def check_input(event):
    if entry.get().strip() == "":
        button.config(state="disabled")
    else:
        button.config(state="normal")

window = tk.Tk()
window.title("Square Calculator")
window.geometry("320x220")

label = tk.Label(window, text="Enter a number:")
label.pack(pady=5)

entry = tk.Entry(window)
entry.pack(pady=5)
entry.bind("<KeyRelease>", check_input)

button = tk.Button(window, text="Calculate Square", command=calculate_square, state="disabled")
button.pack(pady=5)

clear_button = tk.Button(window, text="Clear", command=clear_fields)
clear_button.pack(pady=5)

result_label = tk.Label(window, text="Result:")
result_label.pack(pady=10)

window.mainloop()