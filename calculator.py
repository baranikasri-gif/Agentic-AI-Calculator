import operations
print(" AI CALCULATOR ")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = int(input("Choose an operation: "))
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if choice == 1:
    result = operations.addition(num1, num2)

elif choice == 2:
    result = operations.subtraction(num1, num2)

elif choice == 3:
    result = operations.multiplication(num1, num2)

elif choice == 4:
    result = operations.division(num1, num2)

else:
    result = "Invalid choice"

print("Result:", result)