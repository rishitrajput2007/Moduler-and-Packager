from packages import *


def datetime_menu():
    while True:
        print("Datetime and Time Operations")
        print("1. Current Date and Time")
        print("2. Calculate difference between two dates/times")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == '1':
            current_datetime()

        elif choice == '2':
            date_diff()

        elif choice == '3':
            formate_date()

        elif choice == '4':
            stopwatch()

        elif choice == '5':
            countdown()

        elif choice == '6':
            break


def math_menu():
    while True:
        print("\nMathematical Operations")
        print("1. Factorial")
        print("2. Compound Interest")
        print("3. Trigonometry")
        print("4. Area of Circle")
        print("5. Back")

        choice = input("Enter choice: ")

        if choice == '1':
            factorial()

        elif choice == '2':
            c_i()

        elif choice == '3':
            trigonometry()

        elif choice == '4':
            area_shape()

        elif choice == '5':
            break


def random_menu():
    while True:
        print("\nRandom Data Generation")
        print("1. Random Number")
        print("2. Random List")
        print("3. Random Password")
        print("4. Random OTP")
        print("5. Back")

        choice = input("Enter choice: ")

        if choice == '1':
            random_number()

        elif choice == '2':
            random_list()

        elif choice == '3':
            random_password()

        elif choice == '4':
            random_otp()

        elif choice == '5':
            break


def file_menu():
    while True:
        print("\nFile Operations")
        print("1. Create File")
        print("2. Write File")
        print("3. Read File")
        print("4. Append File")
        print("5. Back")

        choice = input("Enter choice: ")

        if choice == '1':
            create_file()

        elif choice == '2':
            write_file()

        elif choice == '3':
            read_file()

        elif choice == '4':
            append_file()

        elif choice == '5':
            break


def main():
    while True:
        print("\n===== Multi-Utility Toolkit =====")
        print("\n1. Datetime Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate UUID")
        print("5. File Operations")
        print("6. Explore Module")
        print("7. Exit\n")

        choice = input("Enter choice: ")

        if choice == '1':
            datetime_menu()

        elif choice == '2':
            math_menu()

        elif choice == '3':
            random_menu()

        elif choice == '4':
            generate_uuid()

        elif choice == '5':
            file_menu()

        elif choice == '6':
            explore_module()

        elif choice == '7':
            print("Thank you for using the Multi-Utility Toolkit!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()