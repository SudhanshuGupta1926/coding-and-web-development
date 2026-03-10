#Project 1: Calculator (python)
print("Welcome to Sudhanshu's Calculator")

while True:

    operator = input("Choose operator (+, -, *, /, %, ^): ")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if operator == '+':
        print("Result:", num1 + num2)

    elif operator == '-':
        print("Result:", num1 - num2)

    elif operator == '*':
        print("Result:", num1 * num2)

    elif operator == '/':
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero")

    elif operator == '%':
        if num2 != 0:
            print("Result:", num1 % num2)
        else:
            print("Cannot divide by zero")

    elif operator == '^':
        print("Result:", num1 ** num2)

    else:
        print("Invalid operator")

    choice = input("Continue? (y/n): ")

    if choice.lower() == 'n':
        print("Calculator closed")
        break