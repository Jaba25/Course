# Task 7: File Handling and Data Processing
# Practice reading and writing files

import os

print("=== Task 7: File Handling ===\n")

# TODO: Create a text file with a list of names (one per line)
names_to_write = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"]
with open("names.txt", "w") as file:
    for name in names_to_write:
        file.write(name + "\n")

# Write names to file
print("Creating names.txt file...")
# Your code here - use 'with open()' to write names

# TODO: Read the file and print each name
print("\nReading names from file:")
with open("names.txt", "r") as file:
    names = file.readlines()
    print(names)
# Your code here - read and print each name

# TODO: Count how many names are in the file
print("\nCounting names in file:")

with open("names.txt", "r") as file:
    lines = file.readlines()
    count = len(lines)

print(f"there are {count} names in the file")
# Your code here - count and print the number of names

# TODO: Create a new file with names sorted alphabetically
print("\nCreating sorted_names.txt with alphabetically sorted names:")
# Your code here - read names, sort them, write to new file
with open("names.txt", "r") as file:
    names = file.readlines()

names = [name.strip() for name in names]
names.sort()

with open("sorted_names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")


# TODO: Read a file with numbers and calculate their sum
# First, create a numbers file
numbers_to_write = [10, 25, 30, 45, 50, 15, 20]
print(f"\nCreating numbers.txt with: {numbers_to_write}")
# Your code here - write numbers to file (one per line)
with open("numbers.txt", "w") as file:
    for number in numbers_to_write:
        file.write(str(number) + "\n")


print("\nReading numbers and calculating sum:")
# Your code here - read numbers from file and calculate sum

with open("numbers.txt", "r") as file:
    numbers = [int(line.strip()) for line in file]

total = sum(numbers)
print(f"the sum of numbers is: {total}")

# BONUS CHALLENGES:
print("\n=== Bonus Challenges ===")

# TODO: Create a CSV-like file with person data
print("Creating people_data.txt:")
people_data = [
    "Name,Age,City",
    "Alice,25,New York",
    "Bob,30,London", 
    "Charlie,35,Paris"
]
# Your code here - write this data to a file

with open("people_data.txt", "w") as file:
    for row in people_data:
        file.write(row + "\n")

# TODO: Read the CSV-like file and parse it
print("\nReading and parsing people data:")
# Your code here - read file and print in a nice format
people = []
with open("people_data.txt", "r") as file:
    lines = file.readlines()
header = lines[0].strip().split(",")

for line in lines[1:]:
    values = line.strip().split(",")
    person = dict(zip(header, values))
    people.append(person)

for p in people:
    print(p)

# TODO: Handle file errors gracefully
print("\nTrying to read a non-existent file:")
# Your code here - try to read "missing_file.txt" and handle the error
try:
    with open('missing_file.txt', 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("Permission denied!")
except Exception as e:
    print(f"Error: {e}")

# TODO: Append new names to existing file
print("\nAppending new names to names.txt:")
new_names = ["Grace", "Henry", "Ivy"]
# Your code here - append these names to the existing file

with open("names.txt", "a") as file:
    for name in new_names:
        file.write(name + "\n")


# TODO: Read file and filter data
print("\nReading names and filtering (names starting with vowels):")
# Your code here - read names and show only those starting with vowels

with open("names.txt", "r") as file:
    names = file.readlines()
    names_starts_with_vowels = [name for name in names if name[0] in ["A", "E", "I", "O", "U"]]
    print(names_starts_with_vowels)
print("\nTask 7 completed!")

# HINTS:
# - Use 'with open(filename, mode) as file:' for safe file handling
# - Modes: 'r' (read), 'w' (write), 'a' (append)
# - Use file.write() to write, file.read() or file.readlines() to read
# - Use try/except for error handling
# - strip() removes whitespace/newlines from strings
# - split(',') can help parse CSV-like data