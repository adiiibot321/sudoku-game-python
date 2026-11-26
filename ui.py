import tkinter as tk
from tkinter import messagebox
import time
from sudoku import generate_puzzle, is_valid

BG = "#F4F1EA"
DARK = "#20263A"
ORANGE = "#E58A3A"
GIVEN = "#E9EDF5"
USER = "#FFF8EC"
ERROR = "#F8D7DA"
GREEN = "#D8F3DC"

class SudokuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku — Python Project")
        self.root.geometry("720x760")
        self.root.minsize(620, 680)
        self.root.configure(bg=BG)
        self.difficulty = tk.StringVar(value="Medium")
        self.entries = [[None for _ in range(9)] for _ in range(9)]
        self.game_over = False
        self.build_interface()
        self.new_game()
        self.update_timer()

    def build_interface(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=24, pady=(18, 8))
        tk.Label(header, text="SUDOKU", font=("Arial", 27, "bold"),
                 bg=BG, fg=DARK).pack(anchor="w")
        tk.Label(header, text="A logic puzzle built with Python and Tkinter",
                 font=("Arial", 10), bg=BG, fg="#697386").pack(anchor="w")

        top = tk.Frame(self.root, bg=BG)
        top.pack(fill="x", padx=24, pady=10)
        tk.Label(top, text="Difficulty", font=("Arial", 10, "bold"),
                 bg=BG, fg=DARK).pack(side="left")
        menu = tk.OptionMenu(top, self.difficulty, "Easy", "Medium", "Hard")
        menu.config(font=("Arial", 10), bg="white", relief="flat",
                    highlightthickness=0, width=9)
        menu["menu"].config(font=("Arial", 10))
        menu.pack(side="left", padx=8)
        self.timer_label = tk.Label(top, text="Time: 00:00",
                                    font=("Arial", 11, "bold"), bg=BG, fg=DARK)
        self.timer_label.pack(side="right")

        outer = tk.Frame(self.root, bg=DARK, padx=3, pady=3)
        outer.pack(padx=20, pady=12)
        board_frame = tk.Frame(outer, bg="white")
        board_frame.pack()
        for r in range(9):
            for c in range(9):
                cell = tk.Frame(board_frame, bg="#C8CDD6",
                                padx=2 if c % 3 == 0 else 1,
                                pady=2 if r % 3 == 0 else 1)
                cell.grid(row=r, column=c)
                e = tk.Entry(cell, width=2, justify="center",
                             font=("Arial", 18, "bold"), relief="flat",
                             bd=0, bg="white", fg=DARK)
                e.pack(ipadx=4, ipady=6)
                e.bind("<KeyRelease>", lambda event, rr=r, cc=c: self.on_cell_change(rr, cc))
                e.bind("<FocusIn>", lambda event, rr=r, cc=c: self.highlight_related(rr, cc))
                self.entries[r][c] = e

        buttons = tk.Frame(self.root, bg=BG)
        buttons.pack(pady=14)
        for label, command, color in [
            ("New Game", self.new_game, ORANGE),
            ("Check", self.check_board, DARK),
            ("Hint", self.give_hint, "#547A9B"),
            ("Solve", self.solve_game, "#5B8E7D"),
            ("Reset", self.reset_game, "#737B8C")
        ]:
            tk.Button(buttons, text=label, command=command,
                      font=("Arial", 9, "bold"), bg=color, fg="white",
                      activebackground=color, activeforeground="white",
                      relief="flat", bd=0, padx=11, pady=9,
                      cursor="hand2").pack(side="left", padx=4)

        self.status = tk.Label(self.root, text="Fill the empty cells using numbers 1–9.",
                               font=("Arial", 10), bg=BG, fg="#697386")
        self.status.pack(pady=(3, 10))
        tk.Label(self.root, text="■ Given numbers       ■ Your entries",
                 font=("Arial", 9), bg=BG, fg="#697386").pack()
        tk.Label(self.root, text="PYTHON PROJECT  •  SUDOKU GAME",
                 font=("Arial", 8, "bold"), bg=BG, fg="#9AA1AE").pack(side="bottom", pady=12)

    def new_game(self):
        self.puzzle, self.solution = generate_puzzle(self.difficulty.get())
        self.initial_puzzle = [row[:] for row in self.puzzle]
        self.game_over = False
        self.start_time = time.time()
        self.status.config(text="New puzzle generated. Good luck!", fg="#697386")
        for r in range(9):
            for c in range(9):
                e = self.entries[r][c]
                e.config(state="normal")
                e.delete(0, tk.END)
                value = self.puzzle[r][c]
                if value:
                    e.insert(0, str(value))
                    e.config(state="readonly", readonlybackground=GIVEN, fg=DARK)
                else:
                    e.config(bg=USER, fg=ORANGE)

    def clear_highlights(self):
        for row in self.entries:
            for e in row:
                if str(e.cget("state")) != "readonly":
                    e.config(bg=USER)

    def on_cell_change(self, row, col):
        if self.game_over:
            return
        e = self.entries[row][col]
        value = e.get().strip()
        if value and (len(value) != 1 or value not in "123456789"):
            e.delete(0, tk.END)
        e.config(bg=USER)

    def highlight_related(self, row, col):
        self.clear_highlights()
        for i in range(9):
            if str(self.entries[row][i].cget("state")) != "readonly":
                self.entries[row][i].config(bg="#FCE8D5")
            if str(self.entries[i][col].cget("state")) != "readonly":
                self.entries[i][col].config(bg="#FCE8D5")
        sr, sc = (row // 3) * 3, (col // 3) * 3
        for r in range(sr, sr + 3):
            for c in range(sc, sc + 3):
                if str(self.entries[r][c].cget("state")) != "readonly":
                    self.entries[r][c].config(bg="#FCE8D5")
        if str(self.entries[row][col].cget("state")) != "readonly":
            self.entries[row][col].config(bg="#F6C99F")

    def read_board(self):
        board = []
        for r in range(9):
            row = []
            for c in range(9):
                value = self.entries[r][c].get().strip()
                if not value:
                    row.append(0)
                elif len(value) == 1 and value in "123456789":
                    row.append(int(value))
                else:
                    return None
            board.append(row)
        return board

    def check_board(self):
        board = self.read_board()
        if board is None:
            self.status.config(text="Use only numbers from 1 to 9.", fg="#B42318")
            return
        for r in range(9):
            for c in range(9):
                value = board[r][c]
                if value == 0:
                    continue
                temp = [line[:] for line in board]
                temp[r][c] = 0
                if not is_valid(temp, r, c, value):
                    self.entries[r][c].config(bg=ERROR)
                    self.status.config(text="Duplicate found in a row, column, or 3×3 box.",
                                       fg="#B42318")
                    return
        if board == self.solution:
            self.game_over = True
            self.status.config(text="Perfect! You solved the Sudoku!", fg="#16803C")
            messagebox.showinfo("Congratulations", "You solved the Sudoku!")
        elif any(0 in row for row in board):
            self.status.config(text="No rule violations so far. Keep going!", fg="#547A9B")
        else:
            self.status.config(text="No duplicates, but the solution is not complete/correct.",
                               fg="#B7791F")

    def give_hint(self):
        if self.game_over:
            return
        for r in range(9):
            for c in range(9):
                if not self.entries[r][c].get().strip():
                    e = self.entries[r][c]
                    e.insert(0, str(self.solution[r][c]))
                    e.config(fg="#16803C", bg=GREEN)
                    self.status.config(text=f"Hint: filled row {r+1}, column {c+1}.",
                                       fg="#16803C")
                    return
        self.status.config(text="There are no empty cells for a hint.", fg="#697386")

    def solve_game(self):
        if self.game_over:
            return
        for r in range(9):
            for c in range(9):
                e = self.entries[r][c]
                if str(e.cget("state")) != "readonly":
                    e.delete(0, tk.END)
                    e.insert(0, str(self.solution[r][c]))
                    e.config(fg="#16803C", bg=GREEN)
        self.game_over = True
        self.status.config(text="Solution displayed.", fg="#16803C")

    def reset_game(self):
        self.game_over = False
        for r in range(9):
            for c in range(9):
                e = self.entries[r][c]
                if str(e.cget("state")) != "readonly":
                    e.delete(0, tk.END)
                    e.config(bg=USER, fg=ORANGE)
        self.start_time = time.time()
        self.status.config(text="Your entries have been cleared.", fg="#697386")

    def update_timer(self):
        if not self.game_over:
            elapsed = int(time.time() - self.start_time)
            mins, secs = divmod(elapsed, 60)
            self.timer_label.config(text=f"Time: {mins:02d}:{secs:02d}")
        self.root.after(1000, self.update_timer)

def run_app():
    root = tk.Tk()
    SudokuApp(root)
    root.mainloop()

if __name__ == "__main__":
    run_app()
