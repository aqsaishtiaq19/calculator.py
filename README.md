# 🧮 Python Calculator

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Type](https://img.shields.io/badge/Type-Command--Line-black)
![Status](https://img.shields.io/badge/Status-Beginner%20Project-brightgreen)

A simple command-line calculator built in Python. This is my first Python project, made to practice user input, conditionals, and arithmetic operators.

## 📸 Screenshot

![Calculator demo](assets/demo.png)

## ✨ Features

- ➕ Addition, ➖ subtraction, ✖️ multiplication, ➗ division
- 🔢 Modulus (`%`) and power (`**`)
- 🛡️ Division by zero shows a message instead of crashing
- ⚠️ Unsupported operators show "Invalid operator"

## 🔄 How It Works

```mermaid
flowchart TD
    A([Start]) --> B[Enter first value]
    B --> C[Enter second value]
    C --> D[Enter operator]
    D --> E{Which operator?}
    E -->|+ - * % **| F[Calculate and print result]
    E -->|/| G{Second value is 0?}
    G -->|No| F
    G -->|Yes| H[Print: Cannot divide by zero!]
    E -->|Anything else| I[Print: Invalid operator]
    F --> J([End])
    H --> J
    I --> J
```

## 🛠️ Tech Used

![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white&style=for-the-badge)

## 🚀 How to Run

```bash
# 1. Check Python is installed
python --version

# 2. Clone the repository
git clone https://github.com/aqsaishtiaq19/calculator.py.git

# 3. Go into the folder and run
cd calculator.py
python calculator.py
```

## 💻 Example

```
Enter your first value: 10
Enter your second value: 5
Enter your operator (+, -, /, %, **, *): *
50
```

## ⚠️ Known Limitations

- Integers only (decimals like 2.5 are not supported)
- Runs one calculation, then exits
- Non-numeric input causes an error
- Modulus (`%`) with zero is not handled

## 🔮 Future Improvements

- [ ] Support decimal numbers
- [ ] Add input validation with `try/except`
- [ ] Loop so the user can run multiple calculations
- [ ] Handle modulus by zero
- [ ] Add a graphical or web interface

## 👩‍💻 Author

**Aqsa Ishtiaq**
[![GitHub](https://img.shields.io/badge/GitHub-aqsaishtiaq19-181717?logo=github)](https://github.com/aqsaishtiaq19)
