import tkinter as tk
from tkinter import messagebox
import random


root = tk.Tk()
root.title("لعبة X- O ")

player_score = 0
computer_score = 0


def update_score():
    score_label.config(text=f"You: {player_score} | Computer: {computer_score}")

  
def restart_game():
    global board, current_player
    for button in buttons:
        button.config(text="", state=tk.NORMAL)
    board = [""] * 9
    current_player = "X"
    status_label.config(text="")
 
def check_winner():
    global player_score, computer_score
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # صفوف
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # أعمدة
        (0, 4, 8), (2, 4, 6)              # قطرين
    ]
    for i, j, k in wins:
        if board[i] == board[j] == board[k] and board[i] != "":
            for b in buttons:
                b.config(state=tk.DISABLED)
            if board[i] == "X":
                player_score += 1
                status_label.config(text="X wins!")
            else:
                computer_score += 1
                status_label.config(text="O wins!")
            update_score()
            return True

    if "" not in board:
        status_label.config(text="Tie, no Winner!")
        return True
    return False

 
def computer_move():
    empty = [i for i, v in enumerate(board) if v == ""]
    if empty:
        choice = random.choice(empty)
        board[choice] = "O"
        buttons[choice].config(text="O", state=tk.DISABLED)
        check_winner()


def on_click(index):
    if board[index] == "":
        board[index] = "X"
        buttons[index].config(text="X", state=tk.DISABLED)
        if not check_winner():
            computer_move()

 
score_label = tk.Label(root, text="You: 0 | Computer: 0", font=("Arial", 14))
score_label.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

buttons = []
board = [""] * 9
for i in range(9):
    btn = tk.Button(frame, text="", width=6, height=3, font=("Arial", 20),
                    command=lambda i=i: on_click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

status_label = tk.Label(root, text="", font=("Arial", 14))
status_label.pack(pady=10)

restart_btn = tk.Button(root, text="Restart Game", command=restart_game)
restart_btn.pack(pady=10)

root.mainloop()
