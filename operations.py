
import math

# 1. Addition
def add_numbers(a: float, b: float) -> float:
    return a + b

# 2. Subtraction
def subtract_numbers(a: float, b: float) -> float:
    return a - b

# 3. Multiplication
def multiply_numbers(a: float, b: float) -> float:
    return a * b

# 4. Division
def divide_numbers(a: float, b: float):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

# 5. Modulus
def modulus(a: float, b: float):
    if b == 0:
        return "Error: Cannot calculate modulus with zero"
    return a % b

# 6. Exponentiation
def power(a: float, b: float):
    return a ** b

# 7. Floor Division
def floor_division(a: float, b: float):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a // b

# 8. Square Root
def square_root(a: float):
    if a < 0:
        return "Error: Cannot calculate real square root of a negative number"
    return math.sqrt(a)

# 9. Percentage
def percentage(a: float, b: float):
    return (a / 100) * b

# 10. Absolute Value
def absolute_value(a: float):
    return abs(a)

def all_operations(a: float, b: float):
    return {
        "Addition": add_numbers(a, b),
        "Subtraction": subtract_numbers(a, b),
        "Multiplication": multiply_numbers(a, b),
        "Division": divide_numbers(a, b),
        "Modulus": modulus(a, b),
        "Exponentiation": power(a, b),
        "Floor Division": floor_division(a, b),
        "Square Root of first number": square_root(a),
        "Square Root of second number": square_root(b),
        "Percentage (first number % of second)": percentage(a, b),
        "Absolute Value of first number": absolute_value(a),
        "Absolute Value of second number": absolute_value(b)
    }
