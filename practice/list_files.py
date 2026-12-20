
import os

folders = input("Enter the folder names separated by spaces: ").split()

print(f"Folders to check: {folders}")

for folder in folders:
    try:
        files = os.listdir(folder)

    except FileNotFoundError:
        print(f"Folder not found, please provide a valid folder name: {folder}")
        break
    except PermissionError:
        print(f"Permission denied to access the folder: {folder}")
        break
    except NotADirectoryError:
        print(f"Please provide a directory name, not a file: {folder}")
        break
    except Exception as e:
        print(f"An unexpected error occurred while accessing the folder {folder}: {e}")
        break    

    print(f"=======List of files in folder {folder}=======")

    for file in files:
        print(f"File: {file}")
