import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)

        self.current_player = "X"
        self.buttons = [[None for _ in range(3)] for _ in range(3)]


        for i in range(3):
            for j in range(3):
                btn = tk.Button(
                    root,
                    text="",
                    font=("Arial", 30, "bold"),
                    width=5,
                    height=2,
                    relief="raised",
                    bg="#f0f0f0",
                    command=lambda row=i, col=j: self.on_click(row, col)
                )
                btn.grid(row=i, column=j, padx=5, pady=5)
                self.buttons[i][j] = btn

    def on_click(self, row, col):
        btn = self.buttons[row][col]

        # If already marked, ignore
        if btn["text"] != "":
            return


        btn["text"] = self.current_player
        btn["disabledforeground"] = "green" if self.current_player == "X" else "red"
        btn["state"] = "disabled"

        # Check win/draw
        if self.check_winner(self.current_player):
            messagebox.showinfo("Game Over", f"Player {self.current_player} wins! 🎉")
            self.reset_game()
            return
        elif self.is_draw():
            messagebox.showinfo("Game Over", "It's a draw! 🤝")
            self.reset_game()
            return


        self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self, player):

        for row in range(3):
            if all(self.buttons[row][col]["text"] == player for col in range(3)):
                return True


        for col in range(3):
            if all(self.buttons[row][col]["text"] == player for row in range(3)):
                return True


        if all(self.buttons[i][i]["text"] == player for i in range(3)):
            return True
        if all(self.buttons[i][2-i]["text"] == player for i in range(3)):
            return True

        return False

    def is_draw(self):
        return all(self.buttons[i][j]["text"] != "" for i in range(3) for j in range(3))

    def reset_game(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j]["text"] = ""
                self.buttons[i][j]["state"] = "normal"
                self.buttons[i][j]["disabledforeground"] = "black"
        self.current_player = "X"

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
