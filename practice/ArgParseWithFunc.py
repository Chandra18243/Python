import argparse
def calculate(num1, num2, operation):
    if operation == 'add':
        return num1 + num2
    elif operation == 'sub':
        return num1 - num2
    elif operation == 'mul':
        return num1 * num2
    elif operation == 'div':
        if num2 == 0:
            raise ValueError("Cannot divide by zero.")
        return num1 / num2
    else:
        raise ValueError(f"Invalid operation: {operation}")

def main():
    parser = argparse.ArgumentParser(description="Program for mathematical operations")
    parser.add_argument('-n1', '--num1', type=float, required=True, help="First number")
    parser.add_argument('-n2', '--num2', type=float, required=True, help="Second number")
    parser.add_argument(
        '-op', '--operation',
        required=True,
        help="Operation to perform on numbers (add, sub, mul, div)"
    )
    args = parser.parse_args()

    try:
        result = calculate(args.num1, args.num2, args.operation)
        print(f"The result of operation : {result}")
    except ValueError as e:
        print(e)


if __name__ == '__main__':
    main()
