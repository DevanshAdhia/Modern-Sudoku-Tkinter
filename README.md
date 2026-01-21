# Modern Sudoku (Tkinter) 🧩

A sleek, professional Sudoku application that brings a modern dark-mode aesthetic to the classic logic puzzle. Built entirely in Python using the Tkinter framework, this project showcases efficient grid management, recursive algorithms, and event-driven programming.



## ✨ Key Features
* **Backtracking Engine:** Uses a recursive algorithm to generate 100% valid puzzles and verify solutions.
* **Modern Aesthetics:** Deep-space dark theme with high-contrast accents (Emerald Green, Sky Blue, and Amber).
* **Fluid Input:** Supports both **on-screen numpad** for mouse users and **keyboard bindings** for power users.
* **Smart Highlighting:** The active cell and its container are visually highlighted to keep focus.
* **Hint & Validation:** Integrated "Hint" system to help when stuck and "Check" logic to catch errors.

---

## 🛠️ Technical Implementation

### The Solver Logic
The core of the game relies on a **Recursive Backtracking** approach. The algorithm attempts to place numbers 1-9 in empty cells, checking for constraints at every step. If it hits a dead end, it "backtracks" to the previous cell and tries the next number.



### GUI Architecture
* **Frame Nesting:** Uses a complex nesting of `tkinter.Frame` widgets to create the distinct $3 \times 3$ subgrid borders.
* **State Management:** Differentiates between "Original" cells (locked) and "User" cells (editable) using color-coded states.

<img width="1470" height="956" alt="image" src="https://github.com/user-attachments/assets/0ab0487b-1d31-45bc-a310-a630d19bdd43" />
