# import tkinter as tk
# from tkinter import messagebox
# import random

# root = tk.Tk()
# root.title("X-O Game")
# root.geometry("320x450")
# root.config(bg="#ECECEC")

# PLAYER = "X"
# COMPUTER = "O"
# scores = {"player": 0, "computer": 0}

# WIN_LINES = [
#     (0, 1, 2), (3, 4, 5), (6, 7, 8),
#     (0, 3, 6), (1, 4, 7), (2, 5, 8),
#     (0, 4, 8), (2, 4, 6)
# ]

# def update_scoreboard():
#     score_label.config(
#         text=f"Player: {scores['player']}     Computer: {scores['computer']}"
#     )

# tk.Label(root, text="X-O Game",
#          font=("Arial", 16, "bold"),
#          bg="#ECECEC", fg="#333").pack(pady=5)

# score_label = tk.Label(root, font=("Arial", 12, "bold"), bg="#ECECEC")
# score_label.pack()
# update_scoreboard()

# frame = tk.Frame(root, bg="#ECECEC")
# frame.pack(pady=15)
# buttons = []

# for i in range(9):
#     btn = tk.Button(
#         frame, text="", font=("Arial", 20, "bold"),
#         width=5, height=2, bg="#F9F9F9", relief="ridge",
#         command=lambda i=i: player_move(i)
#     )
#     btn.grid(row=i//3, column=i%3, padx=3, pady=3)
#     buttons.append(btn)

# def check_winner():
#     for a, b, c in WIN_LINES:
#         t1, t2, t3 = buttons[a]["text"], buttons[b]["text"], buttons[c]["text"]
#         if t1 == t2 == t3 and t1 != "":
#             for idx in (a, b, c):
#                 buttons[idx].config(bg="#A2FAA3")
#             return t1
#     return None

# def board_full():
#     return all(btn["text"] != "" for btn in buttons)

# def disable_all():
#     for b in buttons:
#         b.config(state="disabled")

# def enable_all():
#     for b in buttons:
#         b.config(state="normal", text="", bg="#F9F9F9")

# def player_move(i):
#     btn = buttons[i]
#     if btn["text"] == "":
#         btn.config(text=PLAYER, state="disabled")
#         handle_turn(PLAYER)

# def computer_move():
#     empty = [i for i, b in enumerate(buttons) if b["text"] == ""]
#     if not empty:
#         return
#     idx = random.choice(empty)
#     buttons[idx].config(text=COMPUTER, state="disabled")
#     handle_turn(COMPUTER)

# def handle_turn(current):
#     winner = check_winner()
#     if winner:
#         if winner == PLAYER:
#             scores["player"] += 1
#         else:
#             scores["computer"] += 1
#         messagebox.showinfo("Result", f"{winner} won")
#         update_scoreboard()
#         disable_all()
#         return

#     if board_full():
#         messagebox.showinfo("Result", "Tie")
#         return

#     if current == PLAYER:
#         root.after(500, computer_move)

# tk.Button(root, text="Play Again",
#           font=("Arial", 12, "bold"),
#           bg="#D9D9D9", command=enable_all).pack(pady=5)

# def reset_scores():
#     scores["player"] = 0
#     scores["computer"] = 0
#     update_scoreboard()
#     enable_all()

# tk.Button(root, text="Reset Scores",
#           font=("Arial", 12, "bold"),
#           bg="#F2C6C6", command=reset_scores).pack(pady=5)

# root.mainloop()




import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.title("X-O Game")
root.geometry("360x500")
root.config(bg="#2E3440")

PLAYER = "X"
COMPUTER = "O"
scores = {"player": 0, "computer": 0}

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def update_scoreboard():
    score_label.config(
        text=f"Player: {scores['player']}     Computer: {scores['computer']}"
    )

header_frame = tk.Frame(root, bg="#2E3440")
header_frame.pack(pady=15)

tk.Label(header_frame, text="X - O GAME",
         font=("Arial", 20, "bold"),
         bg="#2E3440", fg="#88C0D0").pack()

score_label = tk.Label(header_frame, font=("Arial", 12, "bold"),
                       bg="#2E3440", fg="#ECEFF4")
score_label.pack(pady=5)
update_scoreboard()

frame = tk.Frame(root, bg="#2E3440")
frame.pack(pady=20)
buttons = []

for i in range(9):
    btn = tk.Button(
        frame, text="", font=("Arial", 22, "bold"),
        width=5, height=2, bg="#4C566A", fg="#ECEFF4",
        activebackground="#5E81AC", relief="ridge",
        command=lambda i=i: player_move(i)
    )
    btn.grid(row=i//3, column=i%3, padx=6, pady=6)
    buttons.append(btn)

def check_winner():
    for a, b, c in WIN_LINES:
        t1, t2, t3 = buttons[a]["text"], buttons[b]["text"], buttons[c]["text"]
        if t1 == t2 == t3 and t1 != "":
            for idx in (a, b, c):
                buttons[idx].config(bg="#A3BE8C")
            return t1
    return None

def board_full():
    return all(btn["text"] != "" for btn in buttons)

def disable_all():
    for b in buttons:
        b.config(state="disabled")

def enable_all():
    for b in buttons:
        b.config(state="normal", text="", bg="#4C566A", fg="#ECEFF4")

def player_move(i):
    btn = buttons[i]
    if btn["text"] == "":
        btn.config(text=PLAYER, state="disabled", fg="#D08770")
        handle_turn(PLAYER)

def computer_move():
    empty = [i for i, b in enumerate(buttons) if b["text"] == ""]
    if not empty:
        return
    idx = random.choice(empty)
    buttons[idx].config(text=COMPUTER, state="disabled", fg="#81A1C1")
    handle_turn(COMPUTER)

def handle_turn(current):
    winner = check_winner()
    if winner:
        if winner == PLAYER:
            scores["player"] += 1
        else:
            scores["computer"] += 1
        messagebox.showinfo("Result", f"{winner} won")
        update_scoreboard()
        disable_all()
        return

    if board_full():
        messagebox.showinfo("Result", "Tie")
        return

    if current == PLAYER:
        root.after(500, computer_move)

control_frame = tk.Frame(root, bg="#2E3440")
control_frame.pack(pady=10)

tk.Button(control_frame, text="Play Again",
          font=("Arial", 12, "bold"),
          bg="#88C0D0", fg="#2E3440", width=12,
          relief="flat", command=enable_all).grid(row=0, column=0, padx=5)

def reset_scores():
    scores["player"] = 0
    scores["computer"] = 0
    update_scoreboard()
    enable_all()

tk.Button(control_frame, text="Reset Scores",
          font=("Arial", 12, "bold"),
          bg="#BF616A", fg="white", width=12,
          relief="flat", command=reset_scores).grid(row=0, column=1, padx=5)

root.mainloop()