# Python Control Structures: Program Flow Control

## What are Control Structures?
- Code that controls the flow of program execution
- Decide which code runs based on conditions
- Repeat code multiple times with loops

## If/Else Statements

### Basic If Statement
```python
a = 10

if a < 10:
    print("a is less than 10")
else:
    print("a is 10 or greater")
```

### If/Elif/Else (Multiple Conditions)
```python
score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")
```

### Correcting Your Example
Your idea: `if a<10: print("a<10") else ("a>10")`
Issues: Missing indentation, missing `print()` in else

Correct version:
```python
a = 10
if a < 10:
    print("a < 10")
else:
    print("a >= 10")  # Note: should be >= not just >
```

## For Loops (Iterate Over Items)
```python
# Loop through a list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(f"I like {fruit}")

# Loop through numbers
for i in range(5):  # 0, 1, 2, 3, 4
    print(f"Number: {i}")

# Loop through range with start and end
for i in range(2, 8):  # 2, 3, 4, 5, 6, 7
    print(i)
```

## While Loops (Repeat While Condition is True)
```python
# Basic while loop
count = 0
while count < 5:
    print(f"Count: {count}")
    count += 1  # Important: increment to avoid infinite loop

# While loop with user input
user_input = ""
while user_input != "quit":
    user_input = input("Enter 'quit' to exit: ")
    print(f"You entered: {user_input}")
```

## Loop Control Statements
```python
# break - exit the loop early
for i in range(10):
    if i == 5:
        break  # Stop when i equals 5
    print(i)  # Prints 0, 1, 2, 3, 4

# continue - skip to next iteration
for i in range(5):
    if i == 2:
        continue  # Skip when i equals 2
    print(i)  # Prints 0, 1, 3, 4
```

## Nested Control Structures
```python
# If inside loop
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    if num % 2 == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

# Loop inside if
age = 20
if age >= 18:
    print("You can vote for:")
    candidates = ["Alice", "Bob", "Charlie"]
    for candidate in candidates:
        print(f"- {candidate}")
```

## Key Syntax Reminders
- Always use colons `:` after if, else, for, while
- Indent the code block that belongs to the control structure
- Use `elif` for additional conditions (not `else if`)
- Remember to increment counters in while loops to avoid infinite loops

## When to Use Each
- **if/else**: Making decisions based on conditions
- **for loops**: When you know how many times to repeat or have a collection to iterate
- **while loops**: When you need to repeat until a condition changes
- **break/continue**: To control loop flow when needed