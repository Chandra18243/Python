import re

ENVIRONMENTS = {
    "p": "PROD",
    "s": "SYST",
    "t": "TEST",
    "r": "RESE"
}


def get_environment(server):
    server = server.strip().lower()

    result = re.fullmatch(r"svli([pstr])c[a-z0-9]{2}", server)

    if result:
        env = result.group(1)
        return ENVIRONMENTS[env]

    return None


def main():
    server = input("Enter server name: ")

    environment = get_environment(server)

    if environment:
        print(f"Server Name : {server}")
        print(f"Environment : {environment}")
    else:
        print(f"ERROR: Invalid server name '{server}'")


if __name__ == "__main__":
    main()
