<# Python File Handling: Reading and Writing Files

## Your Solution (Corrected)
```python
# Your idea: with open('text.txt', ,'r') as file: content = file.read()print(content)
# Corrected syntax:
with open('text.txt', 'r') as file:
    content = file.read()
    print(content)
```

Great job using the `with` statement - that's the best practice!

## File Modes
- `'r'` - Read (default)
- `'w'` - Write (overwrites existing file)
- `'a'` - Append (adds to end of file)
- `'x'` - Create (fails if file exists)

## Reading Files

### Read Entire File
```python
with open('data.txt', 'r') as file:
    content = file.read()
    print(content)
```

### Read Line by Line
```python
with open('data.txt', 'r') as file:
    for line in file:
        print(line.strip())  # strip() removes newline characters
```

### Read All Lines into List
```python
with open('data.txt', 'r') as file:
    lines = file.readlines()
    print(lines)  # List of strings, each ending with \n
```

### Read One Line at a Time
```python
with open('data.txt', 'r') as file:
    first_line = file.readline()
    second_line = file.readline()
    print(first_line, second_line)
```

## Writing Files

### Write New File (Overwrites)
```python
with open('output.txt', 'w') as file:
    file.write("Hello, World!\n")
    file.write("This is line 2\n")
```

### Append to Existing File
```python
with open('output.txt', 'a') as file:
    file.write("This line is added to the end\n")
```

### Write Multiple Lines
```python
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open('output.txt', 'w') as file:
    file.writelines(lines)
```

## Practical Examples

### Process Numbers from File
```python
# File: numbers.txt contains: 1\n2\n3\n4\n5
with open('numbers.txt', 'r') as file:
    numbers = []
    for line in file:
        numbers.append(int(line.strip()))
    
    # Process the numbers
    total = sum(numbers)
    evens = [num for num in numbers if num % 2 == 0]
    
    print(f"Total: {total}")
    print(f"Even numbers: {evens}")
```

### Read CSV-like Data
```python
# File: students.txt contains: Alice,25,A\nBob,22,B\nCharlie,24,A
with open('students.txt', 'r') as file:
    students = []
    for line in file:
        name, age, grade = line.strip().split(',')
        students.append({
            'name': name,
            'age': int(age),
            'grade': grade
        })
    
    # Find A-grade students
    a_students = [s for s in students if s['grade'] == 'A']
    print(f"A-grade students: {[s['name'] for s in a_students]}")
```

### Write Processed Data
```python
# Process data and save results
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [num for num in data if num % 2 == 0]

with open('results.txt', 'w') as file:
    file.write("Even Numbers Report\n")
    file.write("==================\n")
    for num in evens:
        file.write(f"Number: {num}\n")
    file.write(f"\nTotal even numbers: {len(evens)}\n")
```

## Error Handling with Files
```python
try:
    with open('might_not_exist.txt', 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("Permission denied!")
except Exception as e:
    print(f"Error: {e}")
```

## Why Use `with` Statement?
- Automatically closes file when done (even if error occurs)
- Prevents memory leaks
- Cleaner, more readable code
- Best practice in Python

### Old Way (Not Recommended)
```python
file = open('data.txt', 'r')
content = file.read()
file.close()  # Must remember to close!
```

### Modern Way (Your Approach)
```python
with open('data.txt', 'r') as file:
    content = file.read()
# File automatically closed here
```

## Working with Different File Types

### JSON Files
```python
import json

# Read JSON
with open('data.json', 'r') as file:
    data = json.load(file)

# Write JSON
data = {'name': 'Alice', 'age': 25}
with open('output.json', 'w') as file:
    json.dump(data, file, indent=2)
```

### CSV Files
```python
import csv

# Read CSV
with open('data.csv', 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# Write CSV
data = [['Name', 'Age'], ['Alice', 25], ['Bob', 30]]
with open('output.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(data)
```

## Your Understanding
You correctly used:
- `with open()` statement (best practice!)
- `'r'` mode for reading
- `file.read()` to get content
- The general structure for file handling

Just needed some syntax cleanup with spacing and indentation!