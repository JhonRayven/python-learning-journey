option = input(
    "Choose an option: \n1. Add\n2. Subtract\n3. Multiply \n4. Divide\n5. Exit\n")

if option == "5":
    print("Exiting the calculator goodbye!")
    exit()

num1 = (input("Enter first number: "))
num2 = (input("Enter second number: "))


def add(n1, n2):
    return int(n1) + int(n2)


def sub(n1, n2):
    return int(n1) - int(n2)


def mul(n1, n2):
    return int(n1) * int(n2)


def div(n1, n2):
    return int(n1) / int(n2)


if option == "1":
    addition = add(num1, num2)
    print("Result:", addition)
elif option == "2":
    subtraction = sub(num1, num2)
    print("Result:", subtraction)
elif option == "3":
    multiplication = mul(num1, num2)
    print("Result:", multiplication)
elif option == "4":
    if int(num2) == 0:
        print("Error: Division by zero is not allowed.")
    else:
        division = div(num1, num2)
        print("Result:", division)
else:
    print("Invalid option selected. Please choose a valid option.")
