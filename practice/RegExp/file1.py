import re

mobile_number = input("Enter your mobile number: ")

result = re.match(r"^\+91-\d{10}$", mobile_number)

if result:
    print("Valid mobile number")
else:
    print("Invalid mobile number. Please enter a valid mobile number.")
