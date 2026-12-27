import re

mobile_number = input("Enter your mobile number: ")

result = re.match(r"^(\+91)-(\d{10})$", mobile_number)

if result:
    print("Valid mobile number")
#    print(f"Full Number: {result.group(0)}")
    print(f"Country Code: {result.group(1)}")
    print(f"Mobile Number: {result.group(2)}")
else:
    print("Invalid mobile number")
