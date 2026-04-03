# Banking App (Version 1)

## Description
This is a simple command-line banking program written in Python. It allows a user to deposit, withdraw, check their balance, and exit the program.

## Features
- Deposit money
- Withdraw money
- Check current balance
- Continuous loop until exit

## How It Works
The program uses a single variable (`balance`) to track the user's funds. A while loop keeps the application running and prompts the user for input.

## Lessons Learned
- Basic use of variables (`balance`)
- Control flow using `while` loops
- Conditional statements (`if-elif-else`)
- Handling user input with `input()`
- Simple arithmetic operations

## Limitations / Possible Improvements
- No input validation (can crash on invalid input)
- Allows negative withdrawals (no balance checking)
- Only supports one user
- No data persistence (resets after program ends)

## Future Improvements
- Add input validation using `try-except`
- Prevent overdrawing
- Introduce multiple users
- Save data to a file