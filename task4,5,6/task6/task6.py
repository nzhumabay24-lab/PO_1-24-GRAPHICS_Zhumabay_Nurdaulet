import tkinter as tk
from tkinter import messagebox

def submit():
    name = entry_name.get()
    age = entry_age.get()
    grade = entry_grade.get()

    if name == "" or grade == "":
        messagebox.showerror("Error", "Fields cannot be empty")
        return

    if not age.isdigit():
        messagebox.showerror("Error", "Age must be a number")
        return

    result_label.config(text=f"Student: {name}\nAge: {age}\nGrade: {grade}")

def clear():
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_grade.delete(0, tk.END)
    result_label.config(text="Result:")

root = tk.Tk()
root.title("Student Form")

tk.Label(root, text="Name").grid(row=0, column=0)
tk.Label(root, text="Age").grid(row=1, column=0)
tk.Label(root, text="Grade").grid(row=2, column=0)

entry_name = tk.Entry(root)
entry_age = tk.Entry(root)
entry_grade = tk.Entry(root)

entry_name.grid(row=0, column=1)
entry_age.grid(row=1, column=1)
entry_grade.grid(row=2, column=1)

tk.Button(root, text="Submit", command=submit).grid(row=3, column=0)
tk.Button(root, text="Clear", command=clear).grid(row=3, column=1)

result_label = tk.Label(root, text="Result:")
result_label.grid(row=4, column=0, columnspan=2)

root.mainloop()