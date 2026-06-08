print("===== Calculator =====")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")

choice = int(input("Enter your choice (1-4): "))

num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

if choice == 1:
    result = num1 + num2
    print("Addition =", result)

elif choice == 2:
    result = num1 - num2
    print("Subtraction =", result)

elif choice == 3:
    result = num1 * num2
    print("Multiplication =", result)

elif choice == 4:

    if num2 == 0:
        print("Cannot divide by zero")

    else:
        result = num1 / num2
        print("Division =", result)

elif choice == 5:

    if num2 == 0:
        print("Cannot perform modulus with zero")

    else:
        result = num1 % num2
        print("Modulus =", result)

else:
    print("Invalid Choice")