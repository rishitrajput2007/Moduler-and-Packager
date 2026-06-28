import random
import string


def random_number():
    print(f"Random Number: {random.randint(0, 10000)}")


def random_list():
    numbers = random.sample(range(1, 100), 10)
    print(f"Random List: {numbers}")


def random_password():
    length = int(input("Enter password length: "))
    chars = string.ascii_letters + string.digits + "@#$%&"
    password = ''.join(random.choice(chars) for _ in range(length))
    print(f"Generated password: {password}")


def random_otp():
    otp = random.randint(100000, 999999)
    print(f"Random OTP: {otp}")