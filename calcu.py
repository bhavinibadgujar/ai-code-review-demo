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


def calculate():
    print("Simple Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    try:
        choice = input("Choose an operation (1-4): ").strip()
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))

        operations = {
            "1": ("Result", add),
            "2": ("Result", subtract),
            "3": ("Result", multiply),
            "4": ("Result", divide),
        }

        if choice not in operations:
            print("Invalid operation")
            return

        label, operation = operations[choice]
        print(f"{label}: {operation(a, b)}")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    calculate()
