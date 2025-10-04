# Task 10: Advanced Python Features
# Practice lambda functions, decorators, and advanced concepts

print("=== Task 10: Advanced Python Features ===\n")

# TODO: Use lambda with map() to square a list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Original numbers:", numbers)

# Your code here - use lambda with map() to square all numbers
squared_numbers = list(map(lambda x: x ** 2, numbers))
print("Squared numbers:", list(squared_numbers))

print()

# TODO: Use lambda with filter() to get words starting with 'P'
words = ["Python", "Java", "Programming", "Code", "Project", "Algorithm", "Parse"]
print("Original words:", words)

# Your code here - use lambda with filter() to get words starting with 'P'
p_words = list(filter(lambda x: x[0] == "P", words ))  # Replace with filter() and lambda
print("Words starting with 'P':", list(p_words))

print()

# TODO: Sort a list of dictionaries by a specific key using lambda
students = [
    {"name": "Alice", "grade": 85, "age": 20},
    {"name": "Bob", "grade": 92, "age": 19},
    {"name": "Charlie", "grade": 78, "age": 21},
    {"name": "Diana", "grade": 96, "age": 18}
]

print("Original students:", students)

# Your code here - sort by grade (highest first) using lambda
students_by_grade = sorted(students, key=lambda student: student["grade"], reverse=True)  # Replace with sorted() and lambda
print("Students sorted by grade:", students_by_grade)

# Your code here - sort by age (youngest first) using lambda
students_by_age = sorted(students, key=lambda student: student["age"], reverse=False)   # Replace with sorted() and lambda
print("Students sorted by age:", students_by_age)

print()

# TODO: Create a simple decorator that times function execution
import time
import functools

def timer_decorator(func):
    """A decorator that measures function execution time"""
    # Your code here - create a decorator that prints execution time
    functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        elapsed = end - start
        print(f" Function '{func.__name__} executed in {elapsed:.6f} seconds")
        return result
    return wrapper
    
# Test the decorator
@timer_decorator
def slow_function():
    """A function that takes some time to execute"""
    time.sleep(0.1)  # Simulate slow operation
    return "Function completed!"

@timer_decorator
def fast_function():
    """A fast function"""
    return sum(range(1000))

print("Testing timer decorator:")
# Your code here - call the decorated functions
print(slow_function())
print(fast_function())

print()

# TODO: Use list comprehension with conditional logic
print("=== Advanced List Comprehensions ===")

# Create a list of numbers 1-20, but:
# - If divisible by 3: replace with "Fizz"
# - If divisible by 5: replace with "Buzz" 
# - If divisible by both 3 and 5: replace with "FizzBuzz"
# - Otherwise: keep the number

fizzbuzz_list = ["FizBuzz" if x % 15 == 0
                            else "Fizz" if x % 3 == 0
                            else "Buzz" if x % 5 == 0
                            else
                            x for x in range(1,21)]  # Replace with list comprehension
print("FizzBuzz list:", fizzbuzz_list)

print()

# TODO: Create a dictionary comprehension
print("=== Dictionary Comprehensions ===")

# Create a dictionary where keys are numbers 1-10 and values are their cubes
cubes_dict = {x: x**3 for x in range(1,11)}  # Replace with dictionary comprehension
print("Cubes dictionary:", cubes_dict)

# Create a dictionary from the students list where key=name, value=grade
students = ["jaba", "nika", "saba"]
grades = [99,43,53]

student_grades = {name: grade for name, grade in zip(students, grades)}  # Replace with dictionary comprehension
print("Student grades:", student_grades)

print()

# BONUS CHALLENGES:
print("=== Bonus Challenges ===")

# TODO: Create a closure (function that returns a function)
def create_multiplier(factor):
    """Create a function that multiplies by a given factor"""
    # Your code here - return a function that multiplies by factor
    def multiplier(x):
        return x * factor
    return multiplier

# Test closures
multiply_by_2 = create_multiplier(2)
multiply_by_10 = create_multiplier(10)

print(multiply_by_2(2))
print(multiply_by_10(14))

print("Testing closures:")
# Your code here - test the multiplier functions

# TODO: Use enumerate and zip together
names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
ages = [20, 19, 21]

print("\nUsing enumerate and zip:")
# Your code here - combine all three lists with index numbers
# Expected output: "0: Alice (age 20) scored 85"

for index, (name, score, age) in enumerate(zip(names,scores,ages)):
    print(f"{index}: {name} ({age}) scored {score} ")


# TODO: Create a generator function
def fibonacci_generator(n):
    """Generate first n Fibonacci numbers"""
    # Your code here - use yield to create a generator
    a,b = 0,1
    for _ in range(n):
        yield a
        a,b=b,a+b

print("\nFibonacci generator:")
fib_numbers = list(fibonacci_generator(19))
print(fib_numbers)
# Your code here - use the generator to print first 10 Fibonacci numbers

# TODO: Use any() and all() functions
test_numbers = [2, 4, 6, 8, 10]
mixed_numbers = [1, 2, 3, 4, 5]



print(f"\nTesting any() and all():")
print(f"All numbers in {all(x % 2 == 0 for x in test_numbers)} are even:", )  # Use all() and lambda
print(f"Any number in {any(x % 2 == 0 for x in mixed_numbers)} is even:", )   # Use any() and lambda

# TODO: Advanced string formatting
person = {"name": "Alice", "age": 25, "city": "New York"}
score = 87.6789

print(f"\nAdvanced string formatting:")
# Your code here - use f-strings with formatting options
# Format score to 2 decimal places
# Create a formatted string with person info

print(f"{person['name']} is {person['age']} years old and lives in {person['city']}")
print(f"{person['name']}, score is {score:.2f}")

print("{name} is {age} years old and lives in {city}.".format(**person))
print("{name}'s score is {score:.1f}".format(name=person["name"], score=score))

print("\nTask 10 completed!")

# HINTS:
# - lambda syntax: lambda x: expression
# - map() applies function to all items: map(function, iterable)
# - filter() filters items: filter(function, iterable)
# - sorted() with key: sorted(list, key=lambda x: x['field'])
# - Decorators use @decorator_name above function definition
# - List comprehension with if: [expr for item in list if condition]
# - Dictionary comprehension: {key: value for item in iterable}
# - Closures: functions that "remember" variables from outer scope
# - Generators use 'yield' instead of 'return'
# - any() returns True if any item is True
# - all() returns True if all items are True