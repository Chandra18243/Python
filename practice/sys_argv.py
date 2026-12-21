# Task: Build a Command-Line Calculator Using Functions and sys.argv
# to Perform Addition, Subtraction, and Multiplication with Argument Validation

import sys

def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

if len(sys.argv) != 4:
    print("Usage: python calculator.py num1 operation num2")
    sys.exit(1)

num1 = float(sys.argv[1])
operation = sys.argv[2]
num2 = float(sys.argv[3])

if operation == "add":
    result = add(num1, num2)
    print(f"The addition is {result}")

elif operation == "subtract":
    result = subtract(num1, num2)
    print(f"The subtraction is {result}")

elif operation == "multiply":
    result = multiply(num1, num2)
    print(f"The multiplication is {result}")

else:
    print("Invalid operation")
