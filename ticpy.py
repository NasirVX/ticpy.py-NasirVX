import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")
root.configure(bg="#1e1e1e")

player = "X"
x_score = 0
o_score = 0

# ---------- FUNCTIONS ----------

def click(btn):
    global player, x_score, o_score
    if btn["text"] == "":
        btn["text"] = player
        btn["fg"] = "#00ffff" if player == "X" else "#ff6f61"

        if check():
            if player == "X":
                x_score += 1
            else:
                o_score += 1

            update_score()
            messagebox.showinfo("Game Over", f"Player {player} wins!")
            new_game()

        elif is_draw():
            messagebox.showinfo("Game Over", "It's a draw! No winner.")
            new_game()

        else:
            player = "O" if player == "X" else "X"
            turn_label.config(text=f"Player {player}'s Turn")

def check():
    combos = [
        (b1, b2, b3), (b4, b5, b6), (b7, b8, b9),
        (b1, b4, b7), (b2, b5, b8), (b3, b6, b9),
        (b1, b5, b9), (b3, b5, b7)
    ]
    return any(a["text"] == b["text"] == c["text"] != "" for a, b, c in combos)

def is_draw():
    return all(btn["text"] != "" for btn in buttons)

def new_game():
    global player
    player = "X"
    turn_label.config(text="Player X's Turn")
    for btn in buttons:
        btn.config(text="", fg="black")

def reset_score():
    global x_score, o_score
    x_score = 0
    o_score = 0
    update_score()
    new_game()

def update_score():
    score_label.config(text=f"X: {x_score}   O: {o_score}")

# ---------- UI ----------

turn_label = tk.Label(
    root, text="Player X's Turn",
    font=("Arial", 14),
    bg="#1e1e1e", fg="white"
)
turn_label.grid(row=0, column=0, columnspan=3, pady=5)

score_label = tk.Label(
    root, text="X: 0   O: 0",
    font=("Arial", 12),
    bg="#1e1e1e", fg="white"
)
score_label.grid(row=1, column=0, columnspan=3, pady=5)

buttons = []

for i in range(9):
    btn = tk.Button(
        root, text="", font=("Arial", 20),
        width=5, height=2, bg="#f0f0f0",
        command=lambda i=i: click(buttons[i])
    )
    btn.grid(row=2 + i // 3, column=i % 3, padx=3, pady=3)
    buttons.append(btn)

b1, b2, b3, b4, b5, b6, b7, b8, b9 = buttons

tk.Button(
    root, text="New Game",
    font=("Arial", 12),
    bg="#4caf50", fg="white",
    command=new_game
).grid(row=5, column=0, columnspan=3, sticky="we", pady=5)

tk.Button(
    root, text="Reset Score",
    font=("Arial", 12),
    bg="#f44336", fg="white",
    command=reset_score
).grid(row=6, column=0, columnspan=3, sticky="we", pady=5)

root.mainloop()