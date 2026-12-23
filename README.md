# Python Calculator

A simple command-line calculator built in Python. This is my first Python project, made to practice the basics: user input, conditionals, and arithmetic operators.

## Features

- Takes two whole numbers (integers) and an operator from the user
- Supports `+`, `-`, `*`, `/`, `%`, and `**` (power)
- Shows a message instead of crashing when dividing by zero
- Shows "Invalid operator" for unsupported operators

## Tech Used

- Python 3

## How to Run

1. Make sure Python 3 is installed:
   python --version
2. Clone the repository:
   git clone https://github.com/aqsaishtiaq19/calculator.py.git
3. Go into the project folder and run the program:
   python calculator.py

## Example

Enter your first value: 10
Enter your second value: 5
Enter your operator (+, -, /, %, **, *): *
50

## Known Limitations

- Accepts integers only (decimals like 2.5 are not supported)
- Runs one calculation and then exits
- Entering non-numeric input will cause an error
- Modulus (`%`) with zero is not handled

## Future Improvements

- Support decimal numbers
- Add input validation with `try/except`
- Let the user run multiple calculations in a loop
- Handle modulus by zero
- Add a graphical or web interface

## Author

Aqsa Ishtiaq
GitHub: [aqsaishtiaq19](https://github.com/aqsaishtiaq19)
