import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        operation = operation_var.get()

        if operation == "Add":
            result = num1 + num2
        elif operation == "Subtract":
            result = num1 - num2
        elif operation == "Multiply":
            result = num1 * num2
        elif operation == "Divide":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero")
                return
            result = num1 / num2
        else:
            messagebox.showerror("Error", "Select an operation")
            return

        result_label.config(text=f"Result: {result}")
    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers")

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("350x300")
root.configure(bg="#f0f0f0")
root.resizable(False, False)

heading = tk.Label(root, text="Simple Calculator", font=("Helvetica", 18, "bold"), bg="#f0f0f0")
heading.pack(pady=10)

entry_num1 = tk.Entry(root, font=("Helvetica", 14))
entry_num1.pack(pady=5)
entry_num1.insert(0, "Enter first number")

entry_num2 = tk.Entry(root, font=("Helvetica", 14))
entry_num2.pack(pady=5)
entry_num2.insert(0, "Enter second number")

operation_var = tk.StringVar(value="Add")
operations = ["Add", "Subtract", "Multiply", "Divide"]
operation_menu = tk.OptionMenu(root, operation_var, *operations)
operation_menu.config(font=("Helvetica", 12), width=12)
operation_menu.pack(pady=10)

calc_btn = tk.Button(root, text="Calculate", font=("Helvetica", 14, "bold"), bg="#4caf50", fg="white",
                     command=calculate)
calc_btn.pack(pady=10)

result_label = tk.Label(root, text="Result: ", font=("Helvetica", 16, "bold"), bg="#f0f0f0", fg="#333")
result_label.pack(pady=10)

root.mainloop()
