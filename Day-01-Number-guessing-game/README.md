# Day 01 — Number Guessing Game

A small command-line game that practices Python input, integer conversion, validation, random values, and loop-based control flow.

## Overview

The program chooses a secret integer from 1 to 100 and lets the player enter guesses. Valid guesses receive high/low feedback, while malformed or out-of-range values are rejected.

## What I Learned

- Read terminal input and convert it with `int`.
- Handle conversion errors with `try`/`except`.
- Use a loop, conditionals, a counter, and `random.randint`.
- Separate greeting and game logic into functions.

## What I Built

`Number.py` defines `greet_user()` and `play_game()`. The game allows five valid guesses; invalid inputs do not consume an attempt. A list named `history` records valid guesses but is not subsequently displayed or used.

As currently implemented, guessing correctly prints a success message but does not stop the loop; the program continues until all valid attempts are used and then prints the game-over message. This README describes that behavior rather than implying an early exit.

## Technical Concepts

- Functions, module-level constants, and the `__main__` guard
- Random integer generation
- Input validation and exception handling
- `while` loops, comparisons, and mutable list state

## Technologies Used

- Python standard library: `random`

## Project Structure

```text
Day-01-Number-guessing-game/
├── Number.py
└── README.md
```

## How to Run

From this directory:

```bash
python Number.py
```

No third-party packages are required.

## Results and Output

The script runs interactively in the terminal and prints feedback after each valid guess. No output file or screenshot is stored in this folder.

## Key Takeaways

Input validation belongs at the boundary of an interactive program. The current implementation also illustrates why success conditions should explicitly change loop control.

## Next Steps

Add a tested early-exit path after a correct guess, and either use the guess history in a summary or remove the unused list.
