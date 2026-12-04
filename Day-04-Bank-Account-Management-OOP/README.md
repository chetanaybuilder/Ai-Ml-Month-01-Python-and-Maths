# Day 04 — Bank Account Management with OOP

An in-memory Python class that models basic account state and validates deposits and withdrawals.

## Overview

The project introduces object-oriented programming through a `BankAccount` class. It demonstrates how data and operations can be grouped behind a small interface.

## What I Learned

- Define a class, constructor, instance attributes, and methods.
- Validate state changes and raise `ValueError` for invalid transactions.
- Customize string, representation, equality, and length behavior with special methods.

## What I Built

`main.py` defines `BankAccount`, which stores a holder name and balance. Deposits and withdrawals must be positive, and withdrawals cannot exceed the current balance. The demonstration creates two sample accounts, compares them by holder name, performs transactions, and prints the updated account. Equality is based only on the name; `len(account)` returns the holder-name length.

## Technical Concepts

- Encapsulation of state and behavior
- Constructor validation and exceptions
- `__str__`, `__repr__`, `__eq__`, and `__len__`
- Type hints and an executable `main()` entry point

## Technologies Used

- Python language features only; no external dependencies

## Project Structure

```text
Day-04-Bank-Account-Management-OOP/
├── main.py
└── README.md
```

## How to Run

```bash
python main.py
```

No package installation is needed.

## Results and Output

The script prints the two initial account summaries, a name comparison, the sample deposit and withdrawal, and the final balance. It does not persist account data.

## Key Takeaways

Validation in the constructor and transaction methods protects the object's intended invariants for the demonstrated inputs. The example is an educational in-memory model, not a financial ledger.

## Next Steps

Add focused unit tests for invalid amounts and insufficient funds, and consider representing money with `Decimal` rather than binary floating-point values.
