# Task 4: Functions and Code Organization
# Create reusable functions for common operations

# TODO: Write a function `greet(name)` that returns "Hello, {name}!"
def greet(name):
    return f"Hello, {name}"
print(greet("jaba"))

# TODO: Write a function `calculate_area(length, width)` that returns area
def calculate_area(length, width):
    return length * width
print(f"calculated area is: {calculate_area(6,40)}")

# TODO: Write a function `is_even(number)` that returns True/False
def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False
print(is_even(6))

# TODO: Write a function `get_max(a, b, c)` that returns the largest number
def get_max(a,b,c):
    return max(a,b,c)
print(get_max(5,6,8))

# TODO: Test all functions with different inputs
print(greet("nika"))
print(calculate_area(4,5))
print(is_even(5))
print(get_max(1,2332,234235))

# TODO: Create a simple calculator function that takes two numbers and an operator
def calculatorr():
    a = int(input("შეიყვანეთ პირველი რიცხვი: "))
    x = input("შეიყვანეთ ოპერაცია + - / *: ")
    b = int(input("შეიყვანე მეორე რიცხვი: "))

    if x == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return a / b
    elif x == "+":
        return a + b
    elif x == "-":
        return a - b
    elif x == "*":
        return a * b
    else:
        return "Invalid operator!"
    
print(calculatorr())


# BONUS CHALLENGES:
# - Create a function with default parameters
# - Create a function that accepts variable number of arguments (*args)
# - Create a function that returns multiple values
# - Create a function that calls another function

# Your structure was good, let's complete it:
def greet_with_title(name, title="Mr."):
    return f"Hello, {title} {name}!"

# Test it:
print(greet_with_title("Jaba"))           # Uses default "Mr."
print(greet_with_title("Jaba", "Dr."))    # Uses custom "Dr."

# Your function name was perfect, let's complete it:
def add_all_numbers(*args):
    return sum(args)  # sum() adds all numbers in the tuple

# Test it:
print(add_all_numbers(1, 2, 3))        # Should return 6
print(add_all_numbers(1, 2, 3, 4, 5))  # Should return 15
print(add_all_numbers(10))              # Should return 10

# Your solution was PERFECT! Just adding the test:
def getnameandage():
    name = "jaba"
    age = 21
    return name, age

# Test it (receiving multiple values):
name, age = getnameandage()
print(f"Name: {name}, Age: {age}")

# Alternative way to receive:
result = getnameandage()
print(f"Result tuple: {result}")

# Your double_number was perfect!
def double_number(x):
    return x * 2

# Fix quadruple_number to call double_number twice:
def quadruple_number(x):
    doubled = double_number(x)      # First, double the number
    return double_number(doubled)   # Then double it again

# Test it:
print(f"Double 5: {double_number(5)}")      # Should be 10
print(f"Quadruple 5: {quadruple_number(5)}")  # Should be 20



print("Task 4 completed!")