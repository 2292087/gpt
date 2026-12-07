def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print("Car Booking Calculator")
    print("Addition:", add(100, 50))
    print("Subtraction:", subtract(100, 50))
    print("Multiplication:", multiply(10, 5))
    print("Division:", divide(100, 5))
