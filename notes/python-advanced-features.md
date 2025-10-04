# Python Advanced Features: Level Up Your Code

## Overview
These advanced Python features will transform you from a beginner to an intermediate Python developer. They make your code more concise, powerful, and "Pythonic" - the way experienced Python developers write code.

---

## Lambda Functions: Quick Anonymous Functions

### What are Lambda Functions?
- **Lambda**: A way to create small, anonymous functions in one line
- **Syntax**: `lambda arguments: expression`
- **Use case**: When you need a simple function for a short time

### Basic Lambda Examples
```python
# Regular function
def square(x):
    return x ** 2

# Lambda equivalent
square_lambda = lambda x: x ** 2

print(square(5))        # 25
print(square_lambda(5)) # 25

# Multiple arguments
add = lambda x, y: x + y
print(add(3, 4))        # 7
```

### Lambda with Built-in Functions

#### Using `map()` - Apply function to all items
```python
numbers = [1, 2, 3, 4, 5]

# Traditional way
squares = []
for num in numbers:
    squares.append(num ** 2)

# Lambda with map()
squares = list(map(lambda x: x ** 2, numbers))
print(squares)  # [1, 4, 9, 16, 25]

# Convert strings to uppercase
words = ["hello", "world", "python"]
upper_words = list(map(lambda word: word.upper(), words))
print(upper_words)  # ['HELLO', 'WORLD', 'PYTHON']
```

#### Using `filter()` - Filter items based on condition
```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Get even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4, 6, 8, 10]

# Filter words by length
words = ["cat", "elephant", "dog", "butterfly"]
long_words = list(filter(lambda word: len(word) > 5, words))
print(long_words)  # ['elephant', 'butterfly']
```

#### Using `sorted()` - Sort with custom logic
```python
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]

# Sort by grade (highest first)
by_grade = sorted(students, key=lambda student: student["grade"], reverse=True)
print(by_grade)  # Bob (92), Alice (85), Charlie (78)

# Sort strings by length
words = ["python", "java", "go", "javascript"]
by_length = sorted(words, key=lambda word: len(word))
print(by_length)  # ['go', 'java', 'python', 'javascript']
```

### When to Use Lambda
- ✅ **Good for**: Simple, one-line functions with `map()`, `filter()`, `sorted()`
- ❌ **Avoid for**: Complex logic, multiple statements, reusable functions

---

## Decorators: Modify Function Behavior

### What are Decorators?
- **Decorator**: A function that takes another function and extends its behavior
- **Use cases**: Timing, logging, authentication, caching
- **Syntax**: `@decorator_name` above function definition

### Simple Decorator Example
```python
def my_decorator(func):
    def wrapper():
        print("Something before the function")
        result = func()
        print("Something after the function")
        return result
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Something before the function
# Hello!
# Something after the function
```

### Practical Decorator: Timer
```python
import time
import functools

def timer(func):
    @functools.wraps(func)  # Preserves original function info
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    return wrapper

@timer
def slow_calculation():
    time.sleep(1)
    return sum(range(1000000))

result = slow_calculation()  # Prints execution time
```

### Decorator with Arguments
```python
def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")  # Prints "Hello, Alice!" three times
```

---

## Advanced Comprehensions

### List Comprehensions with Conditions
```python
# Basic: squares of numbers
squares = [x**2 for x in range(10)]

# With condition: even squares only
even_squares = [x**2 for x in range(10) if x % 2 == 0]

# Complex condition: FizzBuzz
fizzbuzz = [
    "FizzBuzz" if x % 15 == 0 else
    "Fizz" if x % 3 == 0 else
    "Buzz" if x % 5 == 0 else
    x
    for x in range(1, 21)
]
```

### Dictionary Comprehensions
```python
# Create dictionary from lists
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
people = {name: age for name, age in zip(names, ages)}
# {'Alice': 25, 'Bob': 30, 'Charlie': 35}

# Transform existing dictionary
scores = {"Alice": 85, "Bob": 92, "Charlie": 78}
letter_grades = {
    name: "A" if score >= 90 else "B" if score >= 80 else "C"
    for name, score in scores.items()
}
```

### Set Comprehensions
```python
# Unique squares
unique_squares = {x**2 for x in [-2, -1, 0, 1, 2]}
# {0, 1, 4}
```

---

## Generators: Memory-Efficient Iterators

### What are Generators?
- **Generator**: Function that returns an iterator using `yield`
- **Benefit**: Memory efficient - generates values on-demand
- **Use case**: Large datasets, infinite sequences

### Basic Generator
```python
def count_up_to(max_num):
    count = 1
    while count <= max_num:
        yield count  # Pause here, return value
        count += 1

# Using the generator
counter = count_up_to(3)
for num in counter:
    print(num)  # 1, 2, 3
```

### Fibonacci Generator
```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Generate first 10 Fibonacci numbers
fib_numbers = list(fibonacci(10))
print(fib_numbers)  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

### Generator vs List
```python
# List - stores all values in memory
def squares_list(n):
    return [x**2 for x in range(n)]

# Generator - generates values on demand
def squares_generator(n):
    for x in range(n):
        yield x**2

# Memory usage difference is huge for large n!
big_list = squares_list(1000000)      # Uses lots of memory
big_gen = squares_generator(1000000)  # Uses minimal memory
```

---

## Closures: Functions that Remember

### What are Closures?
- **Closure**: Function that "remembers" variables from its outer scope
- **Use case**: Creating specialized functions, maintaining state

### Basic Closure
```python
def create_multiplier(factor):
    def multiplier(number):
        return number * factor  # 'factor' is remembered
    return multiplier

# Create specialized functions
double = create_multiplier(2)
triple = create_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15
```

### Practical Closure: Counter
```python
def create_counter():
    count = 0
    
    def counter():
        nonlocal count  # Modify outer variable
        count += 1
        return count
    
    return counter

# Each counter maintains its own state
counter1 = create_counter()
counter2 = create_counter()

print(counter1())  # 1
print(counter1())  # 2
print(counter2())  # 1 (separate counter)
```

---

## Useful Built-in Functions

### `any()` and `all()`
```python
numbers = [2, 4, 6, 8]
mixed = [1, 2, 3, 4]

# all() - True if ALL items are True
print(all(x % 2 == 0 for x in numbers))  # True (all even)
print(all(x % 2 == 0 for x in mixed))    # False (not all even)

# any() - True if ANY item is True
print(any(x % 2 == 0 for x in mixed))    # True (some even)
print(any(x > 10 for x in numbers))      # False (none > 10)
```

### `enumerate()` and `zip()`
```python
# enumerate() - get index and value
fruits = ["apple", "banana", "orange"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# zip() - combine multiple iterables
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["NYC", "LA", "Chicago"]

for name, age, city in zip(names, ages, cities):
    print(f"{name} ({age}) lives in {city}")
```

---

## Advanced String Formatting

### f-strings with Formatting
```python
name = "Alice"
score = 87.6789
price = 1234.56

# Basic f-string
print(f"Hello, {name}!")

# Number formatting
print(f"Score: {score:.2f}")        # 87.68 (2 decimal places)
print(f"Price: ${price:,.2f}")      # $1,234.56 (comma separator)

# Alignment and padding
print(f"Name: {name:>10}")          # Right align in 10 chars
print(f"Name: {name:<10}")          # Left align in 10 chars
print(f"Name: {name:^10}")          # Center align in 10 chars

# Percentage
ratio = 0.875
print(f"Success rate: {ratio:.1%}") # 87.5%
```

### Format Specifications
```python
number = 42

print(f"{number:d}")      # 42 (decimal)
print(f"{number:b}")      # 101010 (binary)
print(f"{number:x}")      # 2a (hexadecimal)
print(f"{number:o}")      # 52 (octal)

# Date formatting
from datetime import datetime
now = datetime.now()
print(f"Today: {now:%Y-%m-%d %H:%M}")  # 2024-01-15 14:30
```

---

## When to Use Each Feature

### Lambda Functions
- ✅ **Use for**: Simple operations with `map()`, `filter()`, `sorted()`
- ❌ **Avoid for**: Complex logic, debugging (hard to trace)

### Decorators
- ✅ **Use for**: Cross-cutting concerns (timing, logging, authentication)
- ❌ **Avoid for**: Core business logic

### Generators
- ✅ **Use for**: Large datasets, streaming data, memory efficiency
- ❌ **Avoid for**: Small datasets where you need random access

### Comprehensions
- ✅ **Use for**: Transforming/filtering data in readable way
- ❌ **Avoid for**: Complex logic that hurts readability

### Closures
- ✅ **Use for**: Creating specialized functions, maintaining state
- ❌ **Avoid for**: Simple functions that don't need state

---

## Practice Tips

1. **Start Simple**: Master basic lambda before complex decorators
2. **Read Code**: Look at popular Python libraries to see these in action
3. **Performance**: Use generators for large datasets
4. **Readability**: Choose comprehensions over loops when they're clearer
5. **Debug**: Regular functions are easier to debug than lambdas

These advanced features make Python code more elegant, efficient, and professional. Master them gradually, and you'll write code that other Python developers will admire! 🐍✨