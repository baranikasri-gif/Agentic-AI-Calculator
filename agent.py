
import re

from operations import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
    modulus,
    power,
    floor_division,
    square_root,
    percentage,
    absolute_value,
    all_operations
)


def extract_numbers(text):
    pattern = r"(?<![a-zA-Z])[-+]?\d*\.?\d+"
    return [float(x) for x in re.findall(pattern, text)]


def format_number(value):
    if isinstance(value, float):
        return f"{value:.10g}"
    return str(value)


def ask_calculator(user_input: str):

    text = user_input.lower().strip()
    numbers = extract_numbers(text)

    if not numbers:
        return "Please enter a calculation with numbers."

    # ALL OPERATIONS
    if "all operation" in text or "all operations" in text:
        if len(numbers) < 2:
            return "Please provide two numbers."

        results = all_operations(numbers[0], numbers[1])

        response = "### All Arithmetic Operations\n\n"
        response += "| Operation | Result |\n|---|---|\n"

        for operation, result in results.items():
            response += (
                f"| {operation} | {format_number(result)} |\n"
            )

        return response

    # SQUARE ROOT
    if "square root" in text or "sqrt" in text:
        result = square_root(numbers[0])
        return f"Square root of {format_number(numbers[0])} = {format_number(result)}"

    # PERCENTAGE
    if "%" in text or "percent" in text or "percentage" in text:
        if len(numbers) < 2:
            return "Please provide the percentage and the base number."

        result = percentage(numbers[0], numbers[1])
        return (
            f"{format_number(numbers[0])}% of "
            f"{format_number(numbers[1])} = {format_number(result)}"
        )

    # ABSOLUTE VALUE
    if "absolute" in text:
        result = absolute_value(numbers[0])
        return f"Absolute value = {format_number(result)}"

    # TWO-NUMBER OPERATIONS
    if len(numbers) < 2:
        return "Please provide two numbers for this operation."

    a, b = numbers[0], numbers[1]

    if "floor" in text:
        result = floor_division(a, b)
        operation = "Floor division"

    elif "modulus" in text or "remainder" in text or "mod" in text:
        result = modulus(a, b)
        operation = "Modulus"

    elif "power" in text or "raised to" in text or "exponent" in text:
        result = power(a, b)
        operation = "Exponentiation"

    elif "multiply" in text or "multiplication" in text or "times" in text:
        result = multiply_numbers(a, b)
        operation = "Multiplication"

    elif "divide" in text or "division" in text or "divided by" in text:
        result = divide_numbers(a, b)
        operation = "Division"

    elif "subtract" in text or "minus" in text:
        result = subtract_numbers(a, b)
        operation = "Subtraction"

    elif "add" in text or "plus" in text or "sum" in text:
        result = add_numbers(a, b)
        operation = "Addition"

    else:
        return (
            "I couldn't identify the operation. "
            "Try addition, subtraction, multiplication, division, "
            "modulus, power, square root or percentage."
        )

    return f"{operation}: {format_number(a)} and {format_number(b)} = {format_number(result)}"
