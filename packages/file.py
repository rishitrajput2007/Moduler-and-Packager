def create_file():
    filename = input("Enter the file name: ")
    with open(filename, 'w') as file:
        pass
    print("File created.")


def write_file():
    filename = input("Enter the file name: ")
    text = input("Enter the data to write: ")
    with open(filename, 'w') as file:
        file.write(text)
    print("Data written.")


def read_file():
    filename = input("Enter the file name: ")
    try:
        with open(filename, 'r') as file:
            print("\nFile content: ")
            print(file.read())
    except FileNotFoundError:
        print("File not found.")


def append_file():
    filename = input("Enter the file name: ")
    text = input("Enter the data to write: ")
    with open(filename, 'a') as file:
        file.write("\n" + text)
    print("Data appended.")