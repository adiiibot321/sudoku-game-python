# Sudoku Game — Python Project

## Features
- 9×9 Sudoku board with randomly generated puzzles
- Easy, Medium and Hard settings
- Tkinter graphical interface
- Input validation and duplicate checking
- Hint, Check, Solve, Reset and New Game buttons
- Timer

## Requirements
- Python 3.9+
- Tkinter (usually included with Python)
- No third-party packages

## Run
Open this folder in PyCharm or VS Code and run:

```bash
python main.py
```

On Ubuntu, if Tkinter is missing:

```bash
sudo apt install python3-tk
```

## Files
- `main.py`: starts the application
- `ui.py`: Tkinter interface and game controls
- `sudoku.py`: Sudoku rules, randomized backtracking solver and puzzle generator

## Note about puzzle difficulty
The generator creates a valid completed grid using randomized backtracking, then removes a different number of cells for each difficulty. It does not currently guarantee a unique solution or use a human-rated difficulty algorithm.
