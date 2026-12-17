# Python Project – Number Guessing Game & Word Counter

## Project Description
This is a beginner-friendly Python project that combines two programs:
1. Number Guessing Game
2. Word Counter

The project uses Python concepts such as loops, conditional statements, functions, file handling, exception handling, and collections.

## Features

### 1. Number Guessing Game
- Generates a random number between 1 and 100.
- Gives the player 5 attempts to guess the number.
- Displays "Too High" or "Too Low" hints.
- Checks invalid inputs.
- Calculates the final score.
- Saves the best score during the game.
- Allows the player to play again.

### 2. Word Counter
- Reads text from `simple.txt`.
- Converts text into lowercase.
- Removes punctuation.
- Counts total and unique words.
- Displays the top 10 most common words.
- Handles missing text files.

## Scoring Rule
- Starting score: 100 points.
- Each wrong guess: -10 points.
- Correct guess: Player wins.
- Best score: Highest score achieved during the game.

**Formula:**

Score = 100 - (Wrong Guesses × 10)

**Example:**

If the player makes 3 wrong guesses:

100 - (3 × 10) = 70 points.

## Technologies Used
- Python 3
- Random Module
- String Module
- Collections Module
- File Handling

## Project Files

```text
number gussing game/
│
├── number_gussing_game.py
├── simple.txt
└── README.md
```

## How to Run

1. Install Python on your computer.
2. Open the project folder in VS Code.
3. Make sure `simple.txt` is in the same folder as the Python file.
4. Open the terminal.
5. Run the following command:

```bash
py number_gussing_game.py
```

## Main Menu

```text
============================
       PYTHON PROJECT
============================
1. Play Number Guessing Game
2. Count Words in a File
3. Quit

Enter your choice:
```

## Learning Outcomes
- Understanding Python functions.
- Working with loops and conditions.
- Generating random numbers.
- Handling invalid inputs.
- Reading text files.
- Counting words using Counter.
- Building a menu-driven Python application.

## Conclusion
This project helped me improve my Python programming skills through practical implementation. It provided hands-on experience with functions, loops, file handling, and exception handling.
