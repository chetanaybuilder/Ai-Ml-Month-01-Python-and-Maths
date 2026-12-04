# Day 05 — Calculator Package and Tests

A terminal calculator organized into reusable arithmetic modules and covered by focused pytest tests.

## Overview

The project separates four arithmetic operations from the command-line interface, providing a small example of Python packages, imports, dispatch, and automated testing.

## What I Learned

- Organize related functions in a package.
- Select behavior through a mapping from operator symbols to functions.
- Handle invalid input and division by zero at the CLI boundary.
- Use parameterized pytest cases to test common operation behavior.

## What I Built

`main.py` repeatedly prompts for `+`, `-`, `*`, or `/`, converts two inputs to floats, calls the mapped operation, and prints the result. Each operation is implemented in its own module under `calculator/`. `tests/test_calculator.py` verifies representative arithmetic and the division-by-zero exception.

## Technical Concepts

- Packages and module imports
- Function dispatch through a dictionary
- Interactive loops and exception handling
- Parameterized unit tests

## Technologies Used

- Python standard library
- pytest (development/test dependency in `requirements-dev.txt`)

## Project Structure

```text
Day-05-Python-Modules-Packages-Testing/
├── calculator/
│   ├── __init__.py
│   ├── addition.py
│   ├── division.py
│   ├── multiplication.py
│   └── subtraction.py
├── tests/
│   └── test_calculator.py
├── main.py
├── requirements-dev.txt
└── README.md
```

## How to Run

From this directory:

```bash
python -m pip install -r requirements-dev.txt
python main.py
```

Run the tests with:

```bash
python -m pytest
```

## Results and Output

The calculator prints each valid calculation or an explanatory input/division error. The tests check four operations and division by zero; no result artifact is generated.

## Key Takeaways

Keeping arithmetic functions independent from user interaction makes them straightforward to import and test.

## Next Steps

Add tests for invalid CLI input and consider defining explicit type annotations and supported numeric types for the operation functions.
