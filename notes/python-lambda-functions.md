# Python Lambda Functions: Anonymous One-Time Functions

## Your Understanding (Perfect!)
You correctly identified that lambda functions are:
- **One-time functions** - used when you need a function just once
- **No need to create variable** - anonymous, don't need to name them
- **For simple operations** - when a full function definition is overkill

## Lambda Syntax
```python
lambda arguments: expression
```

## Comparison: Regular Function vs Lambda

### Regular Function
```python
def square(x):
    return x * x

result = square(5)  # 25
```

### Lambda Function
```python
square = lambda x: x * x
result = square(5)  # 25

# Or use directly without assigning to variable
result = (lambda x: x * x)(5)  # 25
```

## Common Use Cases

### 1. With `map()` Function
```python
# Traditional way
def double(x):
    return x * 2

numbers = [1, 2, 3, 4, 5]
doubled = list(map(double, numbers))
print(doubled)  # [2, 4, 6, 8, 10]

# Lambda way (one-time function!)
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)  # [2, 4, 6, 8, 10]
```

### 2. With `filter()` Function
```python
# Traditional way
def is_even(x):
    return x % 2 == 0

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(is_even, numbers))
print(evens)  # [2, 4, 6, 8, 10]

# Lambda way (remember your perfect list comprehension?)
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4, 6, 8, 10]

# Compare to your list comprehension solution:
evens = [x for x in numbers if x % 2 == 0]  # Still the most Pythonic!
```

### 3. With `sorted()` Function
```python
# Sort list of tuples by second element
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]

# Traditional way
def get_grade(student):
    return student[1]

sorted_students = sorted(students, key=get_grade)

# Lambda way (one-time function!)
sorted_students = sorted(students, key=lambda student: student[1])
print(sorted_students)  # [('Charlie', 78), ('Alice', 85), ('Bob', 90)]
```

### 4. With `reduce()` Function
```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# Traditional way
def multiply(x, y):
    return x * y

product = reduce(multiply, numbers)

# Lambda way
product = reduce(lambda x, y: x * y, numbers)
print(product)  # 120 (1*2*3*4*5)
```

## More Lambda Examples

### Simple Operations
```python
# Addition
add = lambda x, y: x + y
print(add(5, 3))  # 8

# String operations
upper = lambda text: text.upper()
print(upper("hello"))  # "HELLO"

# Conditional logic
max_of_two = lambda x, y: x if x > y else y
print(max_of_two(10, 5))  # 10
```

### Working with Lists of Dictionaries
```python
users = [
    {'name': 'Alice', 'age': 25},
    {'name': 'Bob', 'age': 30},
    {'name': 'Charlie', 'age': 20}
]

# Sort by age using lambda
sorted_by_age = sorted(users, key=lambda user: user['age'])
print(sorted_by_age)

# Filter adults using lambda
adults = list(filter(lambda user: user['age'] >= 21, users))
print(adults)

# Extract names using lambda
names = list(map(lambda user: user['name'], users))
print(names)  # ['Alice', 'Bob', 'Charlie']
```

## Lambda vs List Comprehensions

### When to Use Lambda
```python
# Good for simple operations with map/filter/sorted
doubled = list(map(lambda x: x * 2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
```

### When to Use List Comprehensions (Often Better)
```python
# More readable for most cases
doubled = [x * 2 for x in numbers]
evens = [x for x in numbers if x % 2 == 0]
```

## Limitations of Lambda Functions

### Only Single Expressions
```python
# ✅ This works (single expression)
square = lambda x: x * x

# ❌ This doesn't work (multiple statements)
# complex_func = lambda x: 
#     if x > 0:
#         return x * 2
#     else:
#         return x * -1
```

### Less Readable for Complex Logic
```python
# ❌ Hard to read
result = list(filter(lambda x: x > 0 and x % 2 == 0 and x < 100, numbers))

# ✅ More readable
def is_valid_number(x):
    return x > 0 and x % 2 == 0 and x < 100

result = list(filter(is_valid_number, numbers))

# ✅ Or use list comprehension
result = [x for x in numbers if x > 0 and x % 2 == 0 and x < 100]
```

## When to Use Lambda Functions

### ✅ Good Use Cases:
- Simple operations with `map()`, `filter()`, `sorted()`
- Event handling in GUI applications
- Callback functions
- Quick transformations

### ❌ Avoid Lambda When:
- Logic is complex or multi-line
- You'll use the function multiple times (just define a regular function)
- It makes code less readable

## Connecting to Your Knowledge

### Remember Your Perfect List Comprehension?
```python
# Your solution
evens = [i for i in numbers if i % 2 == 0]

# Lambda equivalent
evens = list(filter(lambda i: i % 2 == 0, numbers))

# Both work, but your list comprehension is more Pythonic!
```

### Lambda with Your Understanding of Functions
```python
# You know functions take parameters and return values
def add(a, b):
    return a + b

# Lambda is just a shortcut for simple functions
add = lambda a, b: a + b
```

## Your Understanding is Spot On!
You correctly identified that lambda functions are:
1. **One-time use** - perfect for situations where you need a function just once
2. **No variable needed** - anonymous functions that don't clutter your namespace
3. **Simple operations** - ideal for basic transformations and filtering

This shows excellent intuition about when and why to use different Python features!