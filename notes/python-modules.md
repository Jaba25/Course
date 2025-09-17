# Python Modules: Code Organization and Reusability

## What are Python Modules?
- Files containing Python code (functions, classes, variables)
- Can be built-in (comes with Python) or custom (you create them)
- Help organize code into separate, reusable files
- Prevent having all code in one massive file

## Types of Modules

### 1. Built-in Modules (Your Understanding)
```python
import math
import random
import datetime
import os

# Using built-in functions
print(math.sqrt(16))        # 4.0
print(random.randint(1, 10)) # Random number 1-10
print(datetime.datetime.now()) # Current date/time
```

### 2. Custom Modules (Your Own Files)
```python
# File: calculator.py
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

# File: main.py
import calculator

result = calculator.add(5, 3)    # 8
result2 = calculator.multiply(4, 2)  # 8
```

## Import Methods

### Basic Import
```python
import math
result = math.sqrt(25)  # Must use module.function
```

### Import Specific Functions
```python
from math import sqrt, pi
result = sqrt(25)       # Can use function directly
print(pi)              # 3.14159...
```

### Import with Alias
```python
import math as m
result = m.sqrt(25)

from datetime import datetime as dt
now = dt.now()
```

### Import Everything (Not Recommended)
```python
from math import *
result = sqrt(25)      # All functions available directly
```

## Creating Your Own Modules

### Example: utils.py
```python
# File: utils.py
def greet(name):
    return f"Hello, {name}!"

def is_even(number):
    return number % 2 == 0

def get_even_numbers(numbers):
    return [num for num in numbers if num % 2 == 0]

# Constants
PI = 3.14159
MAX_USERS = 100
```

### Using Your Module
```python
# File: main.py
import utils

print(utils.greet("Alice"))           # "Hello, Alice!"
print(utils.is_even(4))              # True
evens = utils.get_even_numbers([1,2,3,4,5])  # [2, 4]
print(utils.PI)                      # 3.14159
```

## Organizing Larger Projects

### Project Structure
```
my_project/
├── main.py
├── utils.py
├── calculator.py
└── data_processing/
    ├── __init__.py
    ├── cleaner.py
    └── analyzer.py
```

### Package Example
```python
# File: data_processing/__init__.py
# (Can be empty or contain package initialization code)

# File: data_processing/cleaner.py
def clean_data(data):
    return [item.strip().lower() for item in data]

# File: data_processing/analyzer.py
def analyze_data(data):
    return {"count": len(data), "average": sum(data)/len(data)}

# File: main.py
from data_processing import cleaner, analyzer
# or
from data_processing.cleaner import clean_data
```

## Common Built-in Modules

### Math Module
```python
import math
print(math.sqrt(16))     # 4.0
print(math.pi)           # 3.14159...
print(math.ceil(4.3))    # 5
```

### Random Module
```python
import random
print(random.randint(1, 10))        # Random integer
print(random.choice(['a', 'b', 'c'])) # Random choice
random.shuffle([1, 2, 3, 4])        # Shuffle list
```

### OS Module
```python
import os
print(os.getcwd())       # Current directory
os.mkdir("new_folder")   # Create directory
```

## Why Use Modules?

### Benefits:
- **Organization**: Keep related code together
- **Reusability**: Use same code in multiple projects
- **Maintainability**: Easier to find and fix bugs
- **Collaboration**: Team members can work on different modules
- **Namespace**: Avoid naming conflicts

### Example: Before and After

#### Before (Everything in one file)
```python
# main.py - 500 lines of mixed code
def add(a, b): return a + b
def subtract(a, b): return a - b
def greet(name): return f"Hello {name}"
def clean_data(data): return [item.strip() for item in data]
# ... 400+ more lines
```

#### After (Organized with modules)
```python
# calculator.py
def add(a, b): return a + b
def subtract(a, b): return a - b

# greetings.py  
def greet(name): return f"Hello {name}"

# data_utils.py
def clean_data(data): return [item.strip() for item in data]

# main.py
import calculator
import greetings
import data_utils

result = calculator.add(5, 3)
message = greetings.greet("Alice")
clean = data_utils.clean_data(["  hello  ", "  world  "])
```

## Your Understanding
You correctly identified that modules contain "already written functions" - this is true for built-in modules like `math`, `random`, etc. The key expansion is that you can also create your own modules to organize your code!