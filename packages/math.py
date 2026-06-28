import math


def factorial():
    n = int(input("Enter number: "))
    print("Factorial:", math.factorial(n))


def c_i():
    p = float(input("Enter a principal amount: "))
    r = float(input("Enter rate of intrest: "))
    t = float(input("Enter time in years: "))

    amount = p * (1 + r / 100) ** t

    print(f"Compound Intrest is : {round(amount, 2)}")


def trigonometry():
    angle = float(input("Enter angle in degrees: "))
    rad = math.radians(angle)
    print(f"Sin: {math.sin(rad)}")
    print(f"Cos: {math.cos(rad)}")
    print(f"Tan: {math.tan(rad)}")


def area_shape():
    radius = float(input("Enter radius of circle: "))
    area = math.pi * radius * radius
    print("Area of circle:", round(area, 2))