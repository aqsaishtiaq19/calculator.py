
a = int(input("Enter your first value: "))
b = int(input("Enter your second value: "))

op = input("Enter your operator (+, -, /, %, **, *): ")

if op == "+":
    print(a + b)

elif op == "-":
    print(a - b)

elif op == "*":
    print(a * b)

elif op == "/":
    if b != 0:
        print(a / b)
    else:
        print("Cannot divide by zero!")

elif op == "%":
    print(a % b)

elif op == "**":
    print(a ** b)

else:
    print("Invalid operator")
