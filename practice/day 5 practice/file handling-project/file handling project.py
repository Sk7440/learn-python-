
from pathlib import Path


def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    files = [item for item in items if item.is_file()]

    if not files:
        print("No files found")
        return None

    for i, item in enumerate(files, start=1):
        print(f"{i} : {item}")

    try:
        check = int(input("Please select file number: "))

        if 1 <= check <= len(files):
            return files[check - 1]

        else:
            print("Invalid file number")
            return None

    except ValueError:
        print("Please enter a valid number")
        return None


def createfile():
    try:
        name = input("Please tell your file name: ")
        p = Path(name)

        if not p.exists():
            p.parent.mkdir(parents=True, exist_ok=True)

            with open(p, "w") as fs:
                data = input("What you want to write in this file: ")
                fs.write(data)

            print("FILE CREATED SUCCESSFULLY")

        else:
            print("This file already exists")

    except Exception as err:
        print(f"An error occurred: {err}")


def readfile():
    try:
        p = readfileandfolder()

        if p is not None:
            with open(p, "r") as fs:
                data = fs.read()
                print(data)

    except Exception as err:
        print(f"An error occurred: {err}")


def updatefile():
    try:
        p = readfileandfolder()

        if p is not None:
            with open(p, "a") as fs:
                data = input("What you want to add in this file: ")
                fs.write("\n" + data)

            print("FILE UPDATED SUCCESSFULLY")

    except Exception as err:
        print(f"An error occurred: {err}")


def deletefile():
    try:
        p = readfileandfolder()

        if p is not None:
            p.unlink()
            print("FILE DELETED SUCCESSFULLY")

    except Exception as err:
        print(f"An error occurred: {err}")


while True:

    print("\nPress 1 for creating a file")
    print("Press 2 for reading a file")
    print("Press 3 for updating a file")
    print("Press 4 for deleting a file")
    print("Press 0 for exit")

    try:
        check = int(input("Please tell your response: "))

        if check == 1:
            createfile()

        elif check == 2:
            readfile()

        elif check == 3:
            updatefile()

        elif check == 4:
            deletefile()

        elif check == 0:
            print("Program exited")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter a valid number")