import tkinter as tk
import random

def play(user_choice):
    choices = ["rock", "paper", "scissor"]
    emojis = {"rock": "🪨", "paper": "📄", "scissor": "✂️"}
    computer_choice = random.choice(choices)
    if user_choice == computer_choice:
        result_text = "Tie!"
        result_color = "orange"
    elif (user_choice == "rock" and computer_choice == "scissor") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissor" and computer_choice == "paper"):
        result_text = "You Win!"
        result_color = "green"
    else:
        result_text = "You Lose!"
        result_color = "red"
    user_label.config(text=f"Your Choice: {emojis[user_choice]} {user_choice.capitalize()}")
    computer_label.config(text=f"Computer Choice: {emojis[computer_choice]} {computer_choice.capitalize()}")
    result_label.config(text=result_text, fg=result_color)
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("500x400")
root.configure(bg="#1e1e2f")
root.resizable(False, False)
heading = tk.Label(root, text="🎮 Rock Paper Scissors 🎮", font=("Helvetica", 24, "bold"), bg="#1e1e2f", fg="#f5f5f5")
heading.pack(pady=20)
user_label = tk.Label(root, text="Your Choice: ", font=("Helvetica", 16), bg="#1e1e2f", fg="#f5f5f5")
user_label.pack(pady=5)
computer_label = tk.Label(root, text="Computer Choice: ", font=("Helvetica", 16), bg="#1e1e2f", fg="#f5f5f5")
computer_label.pack(pady=5)
result_label = tk.Label(root, text="Result: ", font=("Helvetica", 22, "bold"), bg="#1e1e2f", fg="#f5f5f5")
result_label.pack(pady=15)
button_frame = tk.Frame(root, bg="#1e1e2f")
button_frame.pack(pady=20)

rock_btn = tk.Button(button_frame, text="🪨 Rock", font=("Helvetica", 16), width=10, height=2,
                     command=lambda: play("rock"), bg="#2d2d44", fg="white", activebackground="#3b3b60")
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(button_frame, text="📄 Paper", font=("Helvetica", 16), width=10, height=2,
                      command=lambda: play("paper"), bg="#2d2d44", fg="white", activebackground="#3b3b60")
paper_btn.grid(row=0, column=1, padx=10)

scissor_btn = tk.Button(button_frame, text="✂️ Scissor", font=("Helvetica", 16), width=10, height=2,
                        command=lambda: play("scissor"), bg="#2d2d44", fg="white", activebackground="#3b3b60")
scissor_btn.grid(row=0, column=2, padx=10)
root.mainloop()
