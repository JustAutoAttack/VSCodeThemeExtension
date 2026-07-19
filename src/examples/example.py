# --- Comments ---
# This is a comment
"""This is a docstring"""

# --- Constants & Built-ins ---
PI = 3.14159
MAX_COUNT = 10
print("Hello, world!")  # built-in function: print()

# --- Variables ---
name = "Alice"
age = 30
numbers = [1, 2, 3, 4]


# --- Functions ---
def greet(user_name: str) -> str:
    """Function with type hints and a docstring"""
    message = f"Hello, {user_name}!"
    return message


# --- Classes & Methods ---
class Person:
    species = "Homo sapiens"  # class variable

    def __init__(self, name: str, age: int):
        self.name = name  # instance variable
        self.age = age

    def introduce(self) -> str:
        return f"My name is {self.name}, age {self.age}."


# --- Control Flow ---
for i in range(MAX_COUNT):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")

while age > 0:
    age -= 1
    if age == 25:
        break

try:
    result = numbers[10]
except IndexError as e:
    print(e)
finally:
    print("Finished iteration")


# --- Keywords & Logic ---
def check_even(number: int) -> bool:
    return number % 2 == 0


# --- Type hints & interfaces ---
from typing import List, Optional


def total(values: List[int], multiplier: Optional[int] = 1) -> int:
    return sum(values) * multiplier


# --- Built-in function calls and casts ---
len(numbers)
str(PI)
