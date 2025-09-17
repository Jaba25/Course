# Python Error Handling: Try/Except Blocks

## What is Error Handling?
- Way to catch and handle errors gracefully instead of program crashing
- Allows your program to continue running even when something goes wrong
- Provides better user experience with meaningful error messages

## Basic Try/Except Syntax
```python
try:
    # Code that might cause an error
    risky_code()
except:
    # Code that runs if an error occurs
    print("Something went wrong!")
```

## Common Error Handling Examples

### Handling User Input Errors
```python
# User enters non-numeric input
try:
    age = int(input("Enter your age: "))
    print(f"You are {age} years old")
except ValueError:
    print("Please enter a valid number!")

# Better version with loop
while True:
    try:
        age = int(input("Enter your age: "))
        print(f"You are {age} years old")
        break  # Exit loop if successful
    except ValueError:
        print("Please enter a valid number! Try again.")
```

### Handling Division by Zero
```python
try:
    a = 10
    b = 0
    result = a / b
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero!")
```

### Handling File Operations
```python
try:
    with open("nonexistent_file.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found! Please check the filename.")
```

## Specific Exception Types
```python
try:
    # Various operations that might fail
    number = int("not_a_number")
    result = 10 / 0
    my_list = [1, 2, 3]
    print(my_list[10])
except ValueError:
    print("Invalid value conversion!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except IndexError:
    print("List index out of range!")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Try/Except/Else/Finally
```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
except ValueError:
    print("Invalid input!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    # Runs only if no exception occurred
    print(f"Result: {result}")
finally:
    # Always runs, regardless of exceptions
    print("Operation completed.")
```

## Practical Example: Safe Calculator
```python
def safe_calculator():
    while True:
        try:
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator (+, -, *, /): ")
            num2 = float(input("Enter second number: "))
            
            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                result = num1 / num2
            else:
                print("Invalid operator!")
                continue
                
            print(f"Result: {result}")
            break
            
        except ValueError:
            print("Please enter valid numbers!")
        except ZeroDivisionError:
            print("Cannot divide by zero!")
        except Exception as e:
            print(f"Unexpected error: {e}")

# Usage
safe_calculator()
```

## Best Practices

### Do:
- Catch specific exceptions when possible
- Provide helpful error messages to users
- Use try/except for operations that might fail
- Keep try blocks small and focused

### Don't:
- Use bare `except:` without specifying exception type
- Ignore errors silently
- Put too much code in try block
- Use exceptions for normal program flow

## Your Understanding
You correctly identified that try/except:
- Handles errors gracefully
- Prevents program crashes
- Deals with incorrect user input
- Uses "raise" for custom error handling

The key insight is that it makes your programs more robust and user-friendly!