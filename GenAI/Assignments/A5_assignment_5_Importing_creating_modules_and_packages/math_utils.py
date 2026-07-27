'''
Task 1 : Creating a module named math_utils.py that contains the following functions:
1. add(a, b): Returns the sum of two numbers.
2. subtract(a, b): Returns the difference between two numbers.
3. square(a): Returns the square of a number.
'''

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def square(a):
    return a * a



if __name__ == "__main__":
    # Test the functions
    print("Testing math_utils module:")
    print("Add: 5 + 3 =", add(5, 3))
    print("Subtract: 5 - 3 =", subtract(5, 3))
    print("Square: 4^2 =", square(4))