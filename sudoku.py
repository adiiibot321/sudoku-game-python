import random
from copy import deepcopy

def is_valid(board, row, col, num):
    """Check row, column and 3x3 box for num."""
    if any(board[row][c] == num for c in range(9)):
        return False
    if any(board[r][col] == num for r in range(9)):
        return False
    sr, sc = (row // 3) * 3, (col // 3) * 3
    for r in range(sr, sr + 3):
        for c in range(sc, sc + 3):
            if board[r][c] == num:
                return False
    return True

def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None

def solve_board(board):
    """Backtracking solver; modifies board and returns success/failure."""
    cell = find_empty(board)
    if cell is None:
        return True
    row, col = cell
    nums = list(range(1, 10))
    random.shuffle(nums)
    for num in nums:
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve_board(board):
                return True
            board[row][col] = 0
    return False

def generate_complete_board():
    board = [[0] * 9 for _ in range(9)]
    first_row = list(range(1, 10))
    random.shuffle(first_row)
    board[0] = first_row
    if not solve_board(board):
        raise RuntimeError("Sudoku generation failed.")
    return board

def generate_puzzle(difficulty="Medium"):
    """Return a puzzle and its completed solution."""
    removals = {"Easy": 35, "Medium": 45, "Hard": 52}
    solution = generate_complete_board()
    puzzle = deepcopy(solution)
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    for r, c in cells[:removals.get(difficulty, 45)]:
        puzzle[r][c] = 0
    return puzzle, solution
