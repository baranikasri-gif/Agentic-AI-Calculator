
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_ollama import ChatOllama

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

# ---------------- AI MODEL ----------------

llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0
)


# ---------------- CALCULATOR TOOLS ----------------

@tool
def addition(a: float, b: float):
    """Add two numbers."""
    return add_numbers(a, b)


@tool
def subtraction(a: float, b: float):
    """Subtract the second number from the first."""
    return subtract_numbers(a, b)


@tool
def multiplication(a: float, b: float):
    """Multiply two numbers."""
    return multiply_numbers(a, b)


@tool
def division(a: float, b: float):
    """Divide the first number by the second."""
    return divide_numbers(a, b)


@tool
def modulus_tool(a: float, b: float):
    """Find the remainder after division."""
    return modulus(a, b)


@tool
def exponentiation(a: float, b: float):
    """Calculate the first number raised to the second number."""
    return power(a, b)


@tool
def floor_division_tool(a: float, b: float):
    """Perform floor division."""
    return floor_division(a, b)


@tool
def square_root_tool(a: float):
    """Calculate the square root of a number."""
    return square_root(a)


@tool
def percentage_tool(a: float, b: float):
    """Calculate a percent of a number. First argument is percentage, second is number."""
    return percentage(a, b)


@tool
def absolute_value_tool(a: float):
    """Find the absolute value of a number."""
    return absolute_value(a)


# ---------------- ALL OPERATIONS TOOL ----------------

@tool
def calculate_all_operations(a: float, b: float):
    """
    Calculate all supported arithmetic operations for two numbers.
    Use this tool whenever the user asks for all operations.
    """
    return all_operations(a, b)


# ---------------- REGISTER TOOLS ----------------

tools = [
    addition,
    subtraction,
    multiplication,
    division,
    modulus_tool,
    exponentiation,
    floor_division_tool,
    square_root_tool,
    percentage_tool,
    absolute_value_tool,
    calculate_all_operations
]


# ---------------- CREATE AGENT ----------------

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
        "You are ZenixAI, an intelligent mathematical calculator. "
        "Use calculator tools for all calculations. "
        "Never guess mathematical answers. "

        "When the user asks for all operations on two numbers, "
        "call calculate_all_operations exactly once. "

        "Display all returned operations and results in a clear table. "

        "For individual calculations, select the appropriate tool. "

        "For percentage questions, use percentage_tool. "
        "For square roots, use square_root_tool. "
        "For powers, use exponentiation. "

        "Always explain the result clearly."
    )
)


# ---------------- FUNCTION FOR STREAMLIT ----------------

def ask_calculator(user_input: str):

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": user_input}
        ]
    })

    return result["messages"][-1].content
