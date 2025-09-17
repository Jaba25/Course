# Python Decorators: Modifying Function Behavior

## What are Decorators?
- A way to modify or enhance functions without changing their code
- Think of it like "wrapping" a function with additional functionality
- Uses the `@` symbol above function definitions

## Simple Analogy
Imagine you have a gift (your function). A decorator is like gift wrapping - it adds something extra around the gift without changing what's inside.

## Basic Example
```python
def my_decorator(func):
    def wrapper():
        print("Something before the function")
        func()  # Call the original function
        print("Something after the function")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

# When you call say_hello(), you get:
say_hello()
# Output:
# Something before the function
# Hello!
# Something after the function
```

## Real-World Example: Timing Functions
```python
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)  # Run the original function
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(2)  # Simulate slow operation
    return "Done!"

@timer
def calculate_sum(numbers):
    return sum(numbers)

# Usage
result = slow_function()  # Prints timing info automatically
total = calculate_sum([1, 2, 3, 4, 5])  # Also prints timing info
```

## Common Use Cases

### 1. Logging Function Calls
```python
def log_calls(func):
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        print(f"Arguments: {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

result = add(5, 3)
# Output:
# Calling function: add
# Arguments: (5, 3), {}
# Result: 8
```

### 2. Input Validation
```python
def validate_positive(func):
    def wrapper(number):
        if number < 0:
            raise ValueError("Number must be positive!")
        return func(number)
    return wrapper

@validate_positive
def square_root(n):
    return n ** 0.5

print(square_root(16))  # Works: 4.0
# square_root(-4)       # Raises error: Number must be positive!
```

### 3. Retry on Failure
```python
def retry(max_attempts=3):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt + 1} failed: {e}")
                    if attempt == max_attempts - 1:
                        raise
            return None
        return wrapper
    return decorator

@retry(max_attempts=3)
def unreliable_function():
    import random
    if random.random() < 0.7:  # 70% chance of failure
        raise Exception("Random failure!")
    return "Success!"
```

## Built-in Decorators You Might See

### @property (in classes)
```python
class Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def area(self):
        return 3.14159 * self._radius ** 2
    
    @property
    def diameter(self):
        return self._radius * 2

circle = Circle(5)
print(circle.area)      # 78.54 (calculated automatically)
print(circle.diameter)  # 10
```

### @staticmethod and @classmethod
```python
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b
    
    @classmethod
    def create_calculator(cls):
        return cls()

# Can call without creating instance
result = MathUtils.add(5, 3)
```

## Why Use Decorators?

### Benefits:
- **Don't Repeat Yourself**: Add same functionality to multiple functions
- **Clean Code**: Keep main function focused on its core purpose
- **Reusable**: Same decorator can be used on many functions
- **Flexible**: Easy to add/remove functionality

### Example: Before and After

#### Before (Repetitive)
```python
def function1():
    print("Starting function1")
    # actual function code
    print("Function1 completed")

def function2():
    print("Starting function2")
    # actual function code
    print("Function2 completed")
```

#### After (With Decorator)
```python
def log_execution(func):
    def wrapper():
        print(f"Starting {func.__name__}")
        func()
        print(f"{func.__name__} completed")
    return wrapper

@log_execution
def function1():
    # actual function code
    pass

@log_execution
def function2():
    # actual function code
    pass
```

## When You Might Use Decorators
- **Timing**: Measure how long functions take
- **Logging**: Track when functions are called
- **Authentication**: Check if user is logged in before running function
- **Caching**: Store results to avoid recalculating
- **Validation**: Check inputs before processing
- **Error Handling**: Automatically retry failed operations

## Don't Worry If It Seems Complex!
Decorators are advanced Python - many developers use Python for years before needing to create their own decorators. You'll mostly encounter them in frameworks and libraries, and understanding the concept is more important than memorizing the syntax right now.

The key insight: Decorators let you add functionality to functions without modifying the function itself!