# Task 6: List Comprehensions and Filtering
# Practice creating lists in a more Pythonic way!

# List comprehensions are a concise way to create lists
# Basic syntax: [expression for item in iterable]
# With condition: [expression for item in iterable if condition]

print("=== Task 6: List Comprehensions ===\n")

# TODO: Create a list of squares for numbers 1-10 using list comprehension
# Traditional way with loop:
# squares = []
# for i in range(1, 11):
#     squares.append(i ** 2)

# List comprehension way (write this):
squares = [i ** 2 for i in range(1,11)]  # Replace this with list comprehension
print("Squares 1-10:", squares)


# TODO: Filter even numbers from [1,2,3,4,5,6,7,8,9,10] using list comprehension
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = [even for even in numbers if even % 2 != 1]  # Replace with list comprehension
print("Even numbers:", even_numbers)

# TODO: Create a list of lengths of words in ["python", "java", "javascript", "go"]
words = ["python", "java", "javascript", "go"]
word_lengths = [len(word) for word in words]  # Replace with list comprehension
print("Word lengths:", word_lengths)

# TODO: Convert ["Hello", "World", "Python"] to uppercase using list comprehension
original_words = ["Hello", "World", "Python"]
uppercase_words = [word.upper() for word in original_words]  # Replace with list comprehension
print("Uppercase words:", uppercase_words)

# TODO: Filter words longer than 5 characters from a list of words
all_words = ["cat", "elephant", "dog", "butterfly", "ant", "hippopotamus"]
long_words = [word for word in all_words if len(word) > 5]  # Replace with list comprehension
print("Words longer than 5 chars:", long_words)

# BONUS CHALLENGES:
print("\n=== Bonus Challenges ===")

# TODO: Create a list of numbers divisible by both 2 and 3 from range 1-30
divisible_by_6 = [i for i in range(1,31) if i % 6 == 0]  # Replace with list comprehension
print("Numbers divisible by 6 (1-30):", divisible_by_6)

# TODO: Create a list of first letters from a list of names
names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
first_letters = [i[0] for i in names]  # Replace with list comprehension
print("First letters:", first_letters)

# TODO: Create a nested list comprehension - multiplication table
# Create a 5x5 multiplication table as nested lists
multiplication_table = [i*j for i in range(1,6) for j in range(1,6)]  # Replace with nested list comprehension
print("5x5 Multiplication table:")
for row in multiplication_table:
    print(row)

# TODO: Filter and transform - get squares of even numbers only from 1-20
even_squares = [i ** 2 for i in range(1,21) if i % 2 == 0]  # Replace with list comprehension
print("Squares of even numbers (1-20):", even_squares)

# TODO: Work with strings - get words that start with vowels and make them uppercase
sentence_words = ["apple", "banana", "orange", "grape", "kiwi", "mango"]
vowel_words_upper = [i.upper() for i in sentence_words if i[0] in ["a", "e", "i", "o", "u"]]  # Replace with list comprehension
print("Vowel-starting words (uppercase):", vowel_words_upper)

print("\n=== Comparison: Traditional vs List Comprehension ===")

# Example showing both approaches:
print("Traditional approach:")
traditional_result = [x*x for x in range(1,6) if x % 2 == 0]
for x in range(1, 6):
    if x % 2 == 0:
        traditional_result.append(x * x)
print("Even squares (traditional):", traditional_result)

print("List comprehension approach:")
comprehension_result = [x * x for x in range(1, 6) if x % 2 == 0]
print("Even squares (comprehension):", comprehension_result)

print("\nTask 6 completed!")

# HINTS:
# - Basic list comprehension: [expression for item in iterable]
# - With condition: [expression for item in iterable if condition]
# - For strings: use .upper(), .lower(), len()
# - For filtering: use conditions like x > 5, x % 2 == 0
# - Vowels can be checked with: word[0].lower() in 'aeiou'
# - Nested comprehensions: [[expression for inner] for outer]