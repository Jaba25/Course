# Python Indentation and Code Structure

## What is Indentation?
- Indentation = spaces or tabs at the beginning of lines
- Python uses indentation to group code blocks together
- Other languages use `{}` braces, but Python uses indentation

## Why Indentation Matters in Python
- Python uses indentation to determine which code belongs together
- Incorrect indentation causes `IndentationError`
- Makes code more readable and forces good formatting

## Basic Indentation Rules
```python
# No indentation for top-level code
print("This is at the top level")

# Indented code belongs to the function
def my_function():
    print("This is inside the function")  # 4 spaces indented
    x = 5                                 # Same level of indentation
    return x

# Back to no indentation
print("This is outside the function again")
```

## Examples with Different Structures

### Functions
```python
def greet(name):
    message = f"Hello, {name}!"  # Indented
    print(message)               # Same indentation level
    return message               # Same indentation level

# Function call (not indented)
greet("Alice")
```

### If Statements
```python
age = 18

if age >= 18:
    print("You are an adult")    # Indented
    print("You can vote")        # Same indentation
else:
    print("You are a minor")     # Indented under else
```

### Loops
```python
numbers = [1, 2, 3, 4, 5]

for num in numbers:
    print(f"Number: {num}")      # Indented
    doubled = num * 2            # Same indentation
    print(f"Doubled: {doubled}") # Same indentation
```

## Common Indentation Mistakes
```python
# WRONG - IndentationError
def bad_function():
print("This will cause an error")  # Not indented!

# WRONG - Mixed indentation
def another_bad_function():
    print("4 spaces")
        print("8 spaces - inconsistent!")  # Different indentation level

# CORRECT
def good_function():
    print("Consistent 4 spaces")
    print("Same level")
```

## Best Practices
- Use 4 spaces for each indentation level (Python standard)
- Be consistent - don't mix tabs and spaces
- Most code editors help with automatic indentation
- Indentation makes your code structure visible and clear

## Why This Explains Your Function Issue
Your original: `def func();a=0return a`
Problem: No indentation after the colon

Correct version:
```python
def func():
    a = 0      # Indented
    return a   # Same indentation level
```