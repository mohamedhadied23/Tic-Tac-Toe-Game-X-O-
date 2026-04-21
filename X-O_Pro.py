import tkinter as tk
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("لعبة X O")
        self.board = [""] * 9
        self.buttons = []
        self.player_score = 0
        self.computer_score = 0
        self.current_player = "X"
        self.vs_computer = tk.BooleanVar(value=True)
        self.build_gui()

    def build_gui(self):
        # اختيار نوع اللعبة
        mode_frame = tk.Frame(self.root)
        mode_frame.pack(pady=5)
        tk.Radiobutton(mode_frame, text="لاعب ضد الكمبيوتر", variable=self.vs_computer, value=True, command=self.reset_game).pack(side=tk.LEFT)
        tk.Radiobutton(mode_frame, text="لاعب ضد لاعب", variable=self.vs_computer, value=False, command=self.reset_game).pack(side=tk.LEFT)

        self.score_label = tk.Label(self.root, text="You: 0 | Computer: 0", font=("Arial", 14))
        self.score_label.pack(pady=10)

        self.frame = tk.Frame(self.root)
        self.frame.pack()

        for i in range(9):
            btn = tk.Button(self.frame, text="", width=6, height=3, font=("Arial", 20),
                            command=lambda i=i: self.handle_click(i))
            btn.grid(row=i//3, column=i%3)
            self.buttons.append(btn)

        self.status_label = tk.Label(self.root, text="", font=("Arial", 14))
        self.status_label.pack(pady=10)

        self.restart_btn = tk.Button(self.root, text="إعادة بدء", command=self.reset_game)
        self.restart_btn.pack(pady=10)

    def update_score(self):
        self.score_label.config(text=f"You: {self.player_score} | Computer: {self.computer_score}")

    def reset_game(self):
        self.board = [""] * 9
        for btn in self.buttons:
            btn.config(text="", state=tk.NORMAL)
        self.status_label.config(text="")
        self.current_player = "X"

    def check_winner(self):
        wins = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]
        for i, j, k in wins:
            if self.board[i] and self.board[i] == self.board[j] == self.board[k]:
                for b in self.buttons:
                    b.config(state=tk.DISABLED)
                winner = self.board[i]
                if self.vs_computer.get() and winner == "O":
                    self.computer_score += 1
                elif winner == "X":
                    self.player_score += 1
                elif not self.vs_computer.get() and winner == "O":
                    self.player_score += 1  # ممكن تعديلها لتكون Player O score
                self.update_score()
                self.status_label.config(text=f"{winner} wins!")
                return True

        if "" not in self.board:
            self.status_label.config(text="تعادل! لا فائز.")
            return True
        return False

    def computer_move(self):
        empty = [i for i, v in enumerate(self.board) if v == ""]
        if empty:
            choice = random.choice(empty)
            self.board[choice] = "O"
            self.buttons[choice].config(text="O", state=tk.DISABLED)
            self.check_winner()

    def handle_click(self, index):
        if self.board[index] != "":
            return

        self.board[index] = self.current_player
        self.buttons[index].config(text=self.current_player, state=tk.DISABLED)

        if self.check_winner():
            return

        if self.vs_computer.get():
            if self.current_player == "X":
                self.current_player = "O"
                self.root.after(500, self.computer_move)
                self.current_player = "X"
        else:
            self.current_player = "O" if self.current_player == "X" else "X"

# تشغيل اللعبة
root = tk.Tk()
game = TicTacToe(root)
root.mainloop()
