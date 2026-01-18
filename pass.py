import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(entry_length.get())
        if length <= 0:
            messagebox.showerror("Error", "Length must be greater than 0")
            return
        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))
        result_var.set(password)
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

root = tk.Tk()
root.title("Password Generator")
root.geometry("500x300")
root.configure(bg="#2c3e50")
root.resizable(False, False)

heading = tk.Label(root, text="🔐 Password Generator", font=("Helvetica", 24, "bold"), bg="#2c3e50", fg="white")
heading.pack(pady=20)

frame = tk.Frame(root, bg="#2c3e50")
frame.pack(pady=10)

label_length = tk.Label(frame, text="Password Length:", font=("Helvetica", 14), bg="#2c3e50", fg="white")
label_length.grid(row=0, column=0, padx=5, pady=5)

entry_length = tk.Entry(frame, font=("Helvetica", 14), width=10)
entry_length.grid(row=0, column=1, padx=5, pady=5)

generate_btn = tk.Button(root, text="Generate Password", font=("Helvetica", 16, "bold"), bg="#e74c3c", fg="white", command=generate_password)
generate_btn.pack(pady=20)

result_var = tk.StringVar()
result_label = tk.Entry(root, textvariable=result_var, font=("Helvetica", 16), width=30, justify="center")
result_label.pack(pady=10)

root.mainloop()
