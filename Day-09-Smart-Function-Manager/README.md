# Day 09 — Smart Function Manager

A reusable decorator that reports each wrapped function's call count, arguments, and return value.

## Overview

This project explores decorators as a way to add behavior around functions without changing their call sites.

## What I Learned

- Wrap a callable with another callable.
- Preserve wrapped-function metadata with `functools.wraps`.
- Use a closure and `nonlocal` state to count calls per decorated function.
- Forward positional and keyword arguments.

## What I Built

`decorators/manager.py` implements `monitor`. Its wrapper prints the function name, per-function invocation number, arguments, and returned value, then returns that value to the caller. `main.py` demonstrates the decorator on addition, multiplication, and greeting functions.

## Technical Concepts

- Decorators, closures, and `nonlocal`
- `*args` and `**kwargs`
- Callable annotations with `typing`
- Function metadata preservation

## Technologies Used

- Python standard library: `functools`, `typing`

The checked-in `requirements.txt` lists NumPy, but the current script does not import or use it.

## Project Structure

```text
Day-09-Smart-Function-Manager/
├── decorators/
│   ├── __init__.py
│   └── manager.py
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

```bash
python main.py
```

No third-party installation is needed for the code as written.

## Results and Output

The program prints monitoring details for four decorated function calls in the terminal. It does not write a log file.

## Key Takeaways

A decorator can add cross-cutting behavior while preserving the original function's result. Printing arguments may expose sensitive values in a real application, so production monitoring needs deliberate data handling.

## Next Steps

Add tests that verify return values, keyword forwarding, metadata, and independent call counts; consider replacing direct printing with a configurable logging interface.
