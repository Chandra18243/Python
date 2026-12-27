import re

mail = input("Enter your email: ")

pattern = r"^([\w.-]+)@([a-zA-Z]+\.[a-zA-Z]{3})$"  # \w matches a-z, A-Z, 0-9, and _; plus . and -

match = re.search(pattern, mail, re.IGNORECASE)

if match:
    print("Valid email")
    print(f"Username: {match.group(1)}")
    print(f"Domain name: {match.group(2)}")
else:
    print("Invalid email")
