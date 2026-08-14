def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # Check division by zero
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b

while True:

    print("\n===== Calculator =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "5":
        print("Calculator closed.")
        break

    # Check for valid operation
    if choice in ["1", "2", "3", "4"]:

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        # Select operation using if-elif-else
        if choice == "1":
            result = add(a, b)
            print("Result:", result)

        elif choice == "2":
            result = subtract(a, b)
            print("Result:", result)

        elif choice == "3":
            result = multiply(a, b)
            print("Result:", result)

        elif choice == "4":
            result = divide(a, b)
            print("Result:", result)

    else:
        print("Invalid choice. Please select 1 to 5.")