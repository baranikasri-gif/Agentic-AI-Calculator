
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

    if not text:
        return "Please type something so I can help you!"

    # GREETINGS
    greetings = ["hi", "hello", "hey", "hii", "good morning",
                 "good afternoon", "good evening"]

    if text in greetings or any(
        text.startswith(g + " ") for g in greetings
    ):
        return (
            "Hello! 👋 Welcome to ZenixAI!\n\n"
            "I'm your smart calculator assistant. "
            "How can I help you today?"
        )

    # CONVERSATIONAL QUESTIONS
    if "how are you" in text:
        return (
            "I'm doing great! 😊 Thanks for asking.\n\n"
            "I'm ready to help you with calculations!"
        )

    if "who are you" in text or "your name" in text:
        return (
            "I'm ZenixAI! 🐉\n\n"
            "Your smart calculator assistant, designed "
            "to make calculations simple and easy."
        )

    if "who created you" in text or "who made you" in text:
        return (
            "I'm ZenixAI, a calculator project created "
            "by my developer!"
        )

    if "what can you do" in text or "your features" in text:
        return (
            "Here is what I can do! 🚀\n\n"
            "- Addition\n"
            "- Subtraction\n"
            "- Multiplication\n"
            "- Division\n"
            "- Modulus\n"
            "- Exponentiation\n"
            "- Floor division\n"
            "- Square root\n"
            "- Percentage\n"
            "- Absolute value\n"
            "- All arithmetic operations together\n\n"
            "You can also chat with me using simple greetings!"
        )

    if "thank" in text:
        return (
            "You're welcome! 😊\n\n"
            "I'm always ready to help with your calculations."
        )

    if text in ["bye", "goodbye", "see you"]:
        return "Goodbye! 👋 Have a wonderful day!"

    # HELP
    if "help" in text:
        return (
            "I'm here to help! Try asking me something like:\n\n"
            "- What is 25 + 15?\n"
            "- Multiply 12 and 5\n"
            "- What is the square root of 144?\n"
            "- Calculate all operations for 20 and 5"
        )

    numbers = extract_numbers(text)

    if not numbers:
        return (
            "I'm not sure how to respond to that yet. 😊\n\n"
            "You can greet me or ask me to perform "
            "an arithmetic calculation."
        )

    # ALL OPERATIONS
    if "all operation" in text:
        if len(numbers) < 2:
            return "Please provide two numbers."

        results = all_operations(numbers[0], numbers[1])

        response = "### All Arithmetic Operations\n\n"
        response += "| Operation | Result |\n|---|---|\n"

        for operation, result in results.items():
            response += f"| {operation} | {format_number(result)} |\n"

        return response

    # SQUARE ROOT
    if "square root" in text or "sqrt" in text:
        result = square_root(numbers[0])
        return (
            f"Square root of {format_number(numbers[0])} "
            f"= {format_number(result)}"
        )

    # PERCENTAGE
    if "percent" in text or "percentage" in text or "%" in text:
        if len(numbers) < 2:
            return "Please provide the percentage and base number."

        result = percentage(numbers[0], numbers[1])
        return (
            f"{format_number(numbers[0])}% of "
            f"{format_number(numbers[1])} = {format_number(result)}"
        )

    # ABSOLUTE VALUE
    if "absolute" in text:
        result = absolute_value(numbers[0])
        return f"Absolute value = {format_number(result)}"

    if len(numbers) < 2:
        return "Please provide two numbers for this operation."

    a, b = numbers[0], numbers[1]

    # FLOOR DIVISION
    if "floor" in text or "//" in text:
        result = floor_division(a, b)
        operation = "Floor division"

    # MODULUS
    elif "modulus" in text or "remainder" in text or "mod" in text:
        result = modulus(a, b)
        operation = "Modulus"

    # EXPONENTIATION
    elif (
        "power" in text
        or "raised to" in text
        or "exponent" in text
        or "**" in text
    ):
        result = power(a, b)
        operation = "Exponentiation"

    # MULTIPLICATION
    elif (
        "multiply" in text
        or "multiplication" in text
        or "times" in text
        or "*" in text
    ):
        result = multiply_numbers(a, b)
        operation = "Multiplication"

    # DIVISION
    elif (
        "divide" in text
        or "division" in text
        or "divided by" in text
        or "/" in text
    ):
        result = divide_numbers(a, b)
        operation = "Division"

    # SUBTRACTION
    elif (
        "subtract" in text
        or "minus" in text
        or re.search(r"\d\s-\s*\d", text)
    ):
        result = subtract_numbers(a, b)
        operation = "Subtraction"

    # ADDITION
    elif (
        "add" in text
        or "plus" in text
        or "sum" in text
        or "+" in text
    ):
        result = add_numbers(a, b)
        operation = "Addition"

    else:
        return (
            "I couldn't identify the operation. "
            "Try addition, subtraction, multiplication, "
            "division, modulus, power or square root."
        )

    return (
        f"{operation}: {format_number(a)} and "
        f"{format_number(b)} = {format_number(result)}"
    )
