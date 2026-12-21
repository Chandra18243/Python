
# Task: List Files and Subdirectories in Multiple User-Specified Folders
# Using Functions and Exception Handling for Invalid Paths and Permission Errors

import os

def list_files_in_folder(folder):
    try:
        files = os.listdir(folder)

    except FileNotFoundError:
        print(f"Folder not found, please provide a valid folder name: {folder}")
        return

    except PermissionError:
        print(f"Permission denied to access the folder: {folder}")
        return

    except NotADirectoryError:
        print(f"Please provide a directory name, not a file: {folder}")
        return

    except Exception as e:
        print(f"An unexpected error occurred while accessing the folder {folder}: {e}")
        return

    print(f"=======List of files in folder {folder}=======")

    for file in files:
        print(f"File: {file}")


def main():
    folders = input("Enter the folder names separated by spaces: ").split()

    print(f"Folders to check: {folders}")

    for folder in folders:
        list_files_in_folder(folder)


if __name__ == "__main__":
    main()
