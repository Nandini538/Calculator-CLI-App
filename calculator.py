def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b
while True:
    print("\n============CALCULATOR_CLI_APP==================")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    option = input("Choose an operation (1-5): ")
    if option == "5":
        print("\nThank you for using the calculator!")
        break
    elif option in ["1", "2", "3", "4"]:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            if option == "1":
                result = add(num1, num2)
                print("Result:", result)
            elif option == "2":
                result = subtract(num1, num2)
                print("Result:", result)
            elif option == "3":
                result = multiply(num1, num2)
                print("Result:", result)
            elif  option== "4":
                if num2 != 0:
                    result = divide(num1, num2)
                    print("Result:", result)
                else:
                    print("Error: Cannot divide by zero!")
        except ValueError:
            print("Invalid input! Please enter numbers only.")
    else:
        print("Invalid choice! Please select between 1 and 5.")

