from tkinter import *
from tkinter import messagebox
import random
import time

class SudokuProfessional:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku")
        self.root.geometry("750x950")
        self.root.configure(bg="#1e272e")
        
        
        self.bg_color = "#1e272e"
        self.grid_bg = "#2f3640"
        self.accent_blue = "#3498db"
        self.text_light = "#dcdde1"
        self.cell_bg = "#f5f6fa"
        self.original_fg = "#2f3640"
        self.user_fg = "#0984e3"
        
        # Game variables
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.solution = [[0 for _ in range(9)] for _ in range(9)]
        self.original_board = [[0 for _ in range(9)] for _ in range(9)]
        self.cells = [[None for _ in range(9)] for _ in range(9)]
        self.selected_cell = None
        self.start_time = time.time()
        
        self.create_widgets()
        self.generate_puzzle("Medium")
        self.update_timer()

    def create_widgets(self):
        # --- Stats Bar ---
        stats_frame = Frame(self.root, bg=self.bg_color)
        stats_frame.pack(pady=10, fill=X)
        
        self.timer_label = Label(stats_frame, text="TIME: 00:00", font=("Courier", 14, "bold"), 
                                bg=self.bg_color, fg=self.accent_blue)
        self.timer_label.pack(side=LEFT, padx=50)
        
        Label(stats_frame, text="SUDOKU PRO", font=("Helvetica", 20, "bold"), 
              bg=self.bg_color, fg=self.text_light).pack(side=LEFT, expand=True)
        
        self.diff_label = Label(stats_frame, text="MED", font=("Helvetica", 12, "bold"), 
                               bg=self.bg_color, fg="#f39c12")
        self.diff_label.pack(side=RIGHT, padx=50)

        # --- Perfect Square Grid Container ---
        # We use grid_columnconfigure 'uniform' to force squareness
        outer_container = Frame(self.root, bg="#dcdde1", bd=3)
        outer_container.pack(pady=10)

        for i in range(3):
            outer_container.grid_columnconfigure(i, weight=1, uniform="group1")
            outer_container.grid_rowconfigure(i, weight=1, uniform="group1")

        for b_row in range(3):
            for b_col in range(3):
                block = Frame(outer_container, bg=self.grid_bg, bd=1)
                block.grid(row=b_row, column=b_col, padx=2, pady=2, sticky="nsew")
                
                for i in range(3):
                    block.grid_columnconfigure(i, weight=1, uniform="subgroup")
                    block.grid_rowconfigure(i, weight=1, uniform="subgroup")
                    for j in range(3):
                        r, c = b_row * 3 + i, b_col * 3 + j
                        
                        # Use a Frame to force the Entry into a square
                        cell_container = Frame(block, bg=self.cell_bg, width=65, height=65)
                        cell_container.grid(row=i, column=j, padx=1, pady=1)
                        cell_container.pack_propagate(False) # Stop frame from shrinking to text size

                        cell = Entry(cell_container, font=("Verdana", 22, "bold"),
                                   justify=CENTER, bg=self.cell_bg, fg=self.original_fg,
                                   relief=FLAT, bd=0, highlightthickness=0)
                        cell.pack(fill=BOTH, expand=True)
                        
                        cell.bind("<Button-1>", lambda e, row=r, col=c: self.cell_clicked(row, col))
                        cell.bind("<Key>", lambda e, row=r, col=c: self.key_pressed(e, row, col))
                        self.cells[r][c] = cell

        # --- Number Pad ---
        numpad_frame = Frame(self.root, bg=self.bg_color)
        numpad_frame.pack(pady=20)

        for num in range(1, 10):
            btn = Button(numpad_frame, text=str(num), font=("Helvetica", 14, "bold"),
                        width=3, bg="#34495e", fg="black", relief=FLAT,
                        activebackground=self.accent_blue, cursor="hand2",
                        command=lambda n=num: self.number_selected(n))
            btn.pack(side=LEFT, padx=5)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=self.accent_blue))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#34495e"))

        # --- Bottom Actions ---
        actions = Frame(self.root, bg=self.bg_color)
        actions.pack(pady=10)
        
        btn_style = {"font": ("Helvetica", 11, "bold"), "relief": FLAT, "width": 12}
        
        Button(actions, text="NEW GAME", bg="#27ae60", fg="black", **btn_style, 
               command=lambda: self.generate_puzzle("Medium")).pack(side=LEFT, padx=10)
        Button(actions, text="HINT", bg="#f39c12", fg="black", **btn_style, 
               command=self.give_hint).pack(side=LEFT, padx=10)
        Button(actions, text="CHECK", bg=self.accent_blue, fg="black", **btn_style, 
               command=self.check_solution).pack(side=LEFT, padx=10)

    # --- Logic ---
    def update_timer(self):
        elapsed = int(time.time() - self.start_time)
        mins, secs = divmod(elapsed, 60)
        self.timer_label.config(text=f"TIME: {mins:02d}:{secs:02d}")
        self.root.after(1000, self.update_timer)

    def generate_puzzle(self, difficulty):
        self.selected_cell = None
        self.start_time = time.time()
        complete_board = self.generate_complete_board()
        self.solution = [row[:] for row in complete_board]
        
        remove_count = {"Easy": 30, "Medium": 45, "Hard": 60}.get(difficulty, 45)
        puzzle = [row[:] for row in complete_board]
        indices = [(i, j) for i in range(9) for j in range(9)]
        random.shuffle(indices)
        
        for i, j in indices[:remove_count]: puzzle[i][j] = 0
        
        self.board = puzzle
        self.original_board = [row[:] for row in puzzle]
        self.update_display()

    def update_display(self):
        for i in range(9):
            for j in range(9):
                cell = self.cells[i][j]
                cell.config(state=NORMAL)
                cell.delete(0, END)
                if self.board[i][j] != 0:
                    cell.insert(0, str(self.board[i][j]))
                    if self.original_board[i][j] != 0:
                        cell.config(fg=self.original_fg, bg=self.cell_bg)
                        cell.config(state=DISABLED)
                    else:
                        cell.config(fg=self.user_fg, bg=self.cell_bg)
                else:
                    cell.config(bg=self.cell_bg)

    def cell_clicked(self, row, col):
        if self.original_board[row][col] == 0:
            if self.selected_cell:
                r, c = self.selected_cell
                self.cells[r][c].master.config(bg=self.cell_bg) # Change container color
                self.cells[r][c].config(bg=self.cell_bg)
            self.selected_cell = (row, col)
            self.cells[row][col].config(bg="#dff9fb")
            self.cells[row][col].master.config(bg="#dff9fb")

    def number_selected(self, num):
        if self.selected_cell:
            r, c = self.selected_cell
            self.board[r][c] = num
            self.cells[r][c].delete(0, END)
            self.cells[r][c].insert(0, str(num))
            self.cells[r][c].config(fg=self.user_fg)
            self.check_auto_win()

    def check_auto_win(self):
        # If the user fills the board correctly, it automatically resets
        if all(self.board[i][j] != 0 for i in range(9) for j in range(9)):
            if self.board == self.solution:
                messagebox.showinfo("Success!", "🎉 Correct! Starting a new game...")
                self.generate_puzzle("Medium")

    def check_solution(self):
        if self.board == self.solution:
            messagebox.showinfo("Sudoku Pro", "Perfect! Starting a new round.")
            self.generate_puzzle("Medium")
        else:
            messagebox.showerror("Sudoku Pro", "There are mistakes. Check carefully!")

    def give_hint(self):
        empty = [(i, j) for i in range(9) for j in range(9) if self.board[i][j] == 0]
        if empty:
            r, c = random.choice(empty)
            self.board[r][c] = self.solution[r][c]
            self.update_display()
            self.cells[r][c].master.config(bg="#7ed6df")
            self.cells[r][c].config(bg="#7ed6df")

    def is_valid(self, b, r, c, n):
        for x in range(9):
            if b[r][x] == n or b[x][c] == n: return False
        br, bc = 3*(r//3), 3*(c//3)
        for i in range(br, br+3):
            for j in range(bc, bc+3):
                if b[i][j] == n: return False
        return True

    def solve_sudoku(self, b):
        for i in range(9):
            for j in range(9):
                if b[i][j] == 0:
                    for n in range(1, 10):
                        if self.is_valid(b, i, j, n):
                            b[i][j] = n
                            if self.solve_sudoku(b): return True
                            b[i][j] = 0
                    return False
        return True

    def generate_complete_board(self):
        board = [[0 for _ in range(9)] for _ in range(9)]
        for box in range(0, 9, 3):
            nums = list(range(1, 10)); random.shuffle(nums)
            for i in range(3):
                for j in range(3): board[box+i][box+j] = nums[i*3+j]
        self.solve_sudoku(board)
        return board

    def key_pressed(self, event, row, col):
        if self.original_board[row][col] != 0: return "break"
        if event.char.isdigit() and event.char != '0':
            self.number_selected(int(event.char))
        elif event.keysym in ['BackSpace', 'Delete']:
            self.board[row][col] = 0
            self.cells[row][col].delete(0, END)
        return "break"

if __name__ == "__main__":
    root = Tk()
    SudokuProfessional(root)
    root.mainloop()