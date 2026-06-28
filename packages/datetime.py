import datetime
import time


def current_datetime():
    curr = datetime.datetime.now()
    print(f"Current date and time is {curr.strftime('%d-%m-%Y %H-%M-%S')} ")


def date_diff():
    dd1 = input("Enter first date (dd-mm-yyyy): ")
    dd2 = input("Enter second date (dd-mm-yyyy): ")

    date1 = datetime.datetime.strptime(dd1, "%d-%m-%Y")
    date2 = datetime.datetime.strptime(dd2, "%d-%m-%Y")

    diff = abs((date2 - date1).days)
    print(f"Difference: {diff} days")


def formate_date():
    d_input = input("Enter date (dd-mm-yyyy): ")
    d_obj = datetime.datetime.strptime(d_input, "%d-%m-%Y")
    custom_format = input(
        "Enter a custom output format (example: %d/%m/%Y, %B %d, %Y, %Y-%m-%d): "
    )
    try:
        formatted_date = d_obj.strftime(custom_format)
        print(f"Formatted Date: {formatted_date}")
    except ValueError:
        print("Invalid format string. Please use valid strftime directives.")


def stopwatch():
    input("Press ENTER KEY to start stopwatch: ")
    start = time.time()
    input("Press ENTER KEY to stop stopwatch: ")
    end = time.time()
    print(f"Elapsed time is {round(end - start, 2)} seconds")


def countdown():
    seconds = int(input("Enter countdown time in seconds: "))
    while seconds:
        mins, secs = divmod(seconds, 60)
        timer = f"{mins:02d}:{secs:02d}"
        print(timer, end="\r")
        time.sleep(1)
        seconds -= 1
    print("Time up.")
