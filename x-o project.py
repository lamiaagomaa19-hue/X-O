
import tkinter as tk
from tkinter import messagebox
import random


root = tk.Tk()
root.title("X-O Game")
root.geometry("300x420")
root.config(bg="#ECECEC")


player_symbol = "X"
computer_symbol = "O"


player_score = 0
computer_score = 0


def update_scoreboard():
    score_label.config(text=f" Player: {player_score}     Computer: {computer_score}")


title_label = tk.Label(root, text="🎮 X-O Game 🎮", font=("Arial", 14, "bold"), bg="#ECECEC")
title_label.pack(pady=5)

score_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#ECECEC")
score_label.pack()
update_scoreboard()

winning_lines = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


buttons = []

frame = tk.Frame(root, bg="#ECECEC")
frame.pack(pady=20)

for i in range(9):
    btn = tk.Button(frame, text="", font=("Arial", 20, "bold"),
                    width=5, height=2, bg="#F9F9F9",
                    command=lambda i=i: player_move(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)


def check_winner():
    for a, b, c in winning_lines:
        t1, t2, t3 = buttons[a]["text"], buttons[b]["text"], buttons[c]["text"]
        if t1 == t2 == t3 and t1 != "":
            return t1
    return None


def board_full():
    return all(btn["text"] != "" for btn in buttons)


def disable_all_buttons():
    for b in buttons:
        b.config(state="disabled")


def player_move(idx):
    global player_score
    btn = buttons[idx]
    if btn["text"] == "":
        btn.config(text=player_symbol, state="disabled")

        winner = check_winner()
        if winner:
            if winner == player_symbol:
                player_score += 1
            messagebox.showinfo("the end", f"{winner} فاز!")
            update_scoreboard()
            disable_all_buttons()
            return

        if board_full():
            messagebox.showinfo("the end", "tie!")
            return

        root.after(300, computer_move)


def computer_move():
    global computer_score
    empty = [i for i, b in enumerate(buttons) if b["text"] == ""]
    if not empty:
        return
    idx = random.choice(empty)
    buttons[idx].config(text=computer_symbol, state="disabled")

    winner = check_winner()
    if winner:
        if winner == computer_symbol:
            computer_score += 1
        messagebox.showinfo("the end ", f"{winner} فاز!")
        update_scoreboard()
        disable_all_buttons()
        return

    if board_full():
        messagebox.showinfo("the end ", "tie!")


def reset_game():
    for b in buttons:
        b.config(text="", state="normal")



reset_btn = tk.Button(root, text=" play again ", font=("Arial", 12, "bold"),
                      bg="#D9D9D9", command=reset_game)
reset_btn.pack(pady=5)


def reset_scores():
    global player_score, computer_score
    player_score = 0
    computer_score = 0
    update_scoreboard()

reset_scores_btn = tk.Button(root, text="Reset Scores", font=("Arial", 12, "bold"),
                             bg="#F2C6C6", command=reset_scores)
reset_scores_btn.pack(pady=5)

root.mainloop()