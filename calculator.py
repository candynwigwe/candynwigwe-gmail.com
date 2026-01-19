#!/usr/bin/env python3
"""
Simple calculator with a common bug pattern
"""

def divide(a, b):
    """Divide two numbers with proper zero division handling"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def calculate_average(numbers):
    """Calculate average of a list of numbers"""
    # BUG: Doesn't handle empty list
    total = sum(numbers)
    return total / len(numbers)

def get_item(items, index):
    """Get item at index - TODO: Add bounds checking"""
    return items[index]

def parse_int(value):
    """Parse string to integer"""
    # HACK: Just casting, no error handling
    return int(value)

if __name__ == "__main__":
    # Test the functions
    print("Division:", divide(10, 2))
    print("Average:", calculate_average([1, 2, 3, 4, 5]))
    print("Item:", get_item([10, 20, 30], 1))
    print("Parsed:", parse_int("42"))
