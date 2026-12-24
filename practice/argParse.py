import argparse

parser = argparse.ArgumentParser(description="Program for mathematical operations")
parser.add_argument('-n1', '--num1', type=float, required=True, help="First number")
parser.add_argument('-n2', '--num2', type=float, required=True, help="Second number")
parser.add_argument(
    '-op', '--operation',
    required=True,
    help="Operation to perform on numbers",
    choices=['add', 'sub', 'mul', 'div']
)

args = parser.parse_args()

result = 0

if args.operation == 'add':
    result = args.num1 + args.num2
elif args.operation == 'sub':
    result = args.num1 - args.num2
elif args.operation == 'mul':
    result = args.num1 * args.num2
elif args.operation == 'div':
    if args.num2 == 0:
        parser.error("Cannot divide by zero.")
    result = args.num1 / args.num2

print(f"result of operation : {result}")


#usage: 
# python calc.py -n1 10 -n2 5 -op add
#                  or
# python calc.py --num1 10 --num2 2 --operation div
