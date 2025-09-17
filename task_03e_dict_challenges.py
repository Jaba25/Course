# Task 3E: Dictionary Challenge Problems
# Solve these real-world dictionary problems

# CHALLENGE 1: Word Counter
# Count how many times each word appears in a sentence
sentence = "the quick brown fox jumps over the lazy dog the fox is quick"
# Expected: {"the": 3, "quick": 2, "brown": 1, "fox": 2, ...}

# SOLUTION:
def word_counter(sentence):
    words = sentence.split()  # Split sentence into words
    word_count = {}
    
    for word in words:
        if word in word_count:
            word_count[word] += 1  # Increment if word exists
        else:
            word_count[word] = 1   # Initialize if new word
    
    return word_count

# Alternative using .get() method:
def word_counter_v2(sentence):
    words = sentence.split()
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    return word_count

result1 = word_counter(sentence)
print(f"Word count: {result1}")

# EXPLANATION:
# - split() breaks sentence into list of words
# - Loop through each word and count occurrences
# - Use if/else or .get() to handle new vs existing words

words = sentence.split()

word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
print(word_count)


# CHALLENGE 2: Group Students by Grade
students = [
    {"name": "Alice", "grade": "A", "subject": "Math"},
    {"name": "Bob", "grade": "B", "subject": "Math"}, 
    {"name": "Charlie", "grade": "A", "subject": "Science"},
    {"name": "David", "grade": "C", "subject": "Math"}
]
# Group by grade: {"A": [Alice, Charlie], "B": [Bob], "C": [David]}

# SOLUTION:
def group_by_grade(students):
    grouped = {}
    
    for student in students:
        grade = student["grade"]
        if grade not in grouped:
            grouped[grade] = []  # Create empty list for new grade
        grouped[grade].append(student["name"])  # Add student name to grade group
    
    return grouped

result2 = group_by_grade(students)
print(f"Students by grade: {result2}")

# EXPLANATION:
# - Loop through each student dictionary
# - Extract the grade as the grouping key
# - Create empty list for new grades
# - Append student names to appropriate grade group




# CHALLENGE 3: Phone Book Search
phone_book = {
    "Alice Johnson": "555-0123",
    "Bob Smith": "555-0456", 
    "Charlie Brown": "555-0789",
    "Alice Cooper": "555-0321"
}
# Find all people whose name contains "Alice"

# SOLUTION:
def search_phone_book(phone_book, search_term):
    results = {}
    
    for name, phone in phone_book.items():
        if search_term.lower() in name.lower():  # Case-insensitive search
            results[name] = phone
    
    return results

# Alternative using dictionary comprehension:
def search_phone_book_v2(phone_book, search_term):
    return {name: phone for name, phone in phone_book.items() 
            if search_term.lower() in name.lower()}

result3 = search_phone_book(phone_book, "Alice")
print(f"People named Alice: {result3}")

# EXPLANATION:
# - Loop through name-phone pairs
# - Use 'in' operator to check if search term is in name
# - Use .lower() for case-insensitive matching
# - Dictionary comprehension provides more concise alternative


# CHALLENGE 4: Shopping Cart with Discounts
cart = {
    "apple": {"price": 1.50, "quantity": 5},
    "banana": {"price": 0.75, "quantity": 8},
    "orange": {"price": 2.00, "quantity": 3}
}
discounts = {"apple": 0.10, "banana": 0.05}  # 10% off apples, 5% off bananas
# Calculate total cost with discounts applied

# SOLUTION:
def calculate_cart_total(cart, discounts):
    total = 0
    
    for item, details in cart.items():
        price = details["price"]
        quantity = details["quantity"]
        
        # Apply discount if available
        if item in discounts:
            discount_rate = discounts[item]
            discounted_price = price * (1 - discount_rate)  # 1 - 0.10 = 0.90 (90% of original)
        else:
            discounted_price = price
        
        item_total = discounted_price * quantity
        total += item_total
        
        print(f"{item}: ${price:.2f} x {quantity} = ${item_total:.2f} "
              f"{'(discounted)' if item in discounts else ''}")
    
    return total

result4 = calculate_cart_total(cart, discounts)
print(f"Total cost: ${result4:.2f}")

# EXPLANATION:
# - Loop through cart items and their details
# - Check if item has discount available
# - Calculate discounted price: original × (1 - discount_rate)
# - Multiply by quantity and add to total


# CHALLENGE 5: JSON-like Data Processing
# Process this nested data structure
data = {
    "users": [
        {"id": 1, "name": "Alice", "posts": [{"title": "Hello", "likes": 10}]},
        {"id": 2, "name": "Bob", "posts": [{"title": "World", "likes": 5}, {"title": "Python", "likes": 15}]}
    ]
}
# Find the user with the most total likes across all posts

# SOLUTION:
def find_most_liked_user(data):
    max_likes = 0
    top_user = None
    
    for user in data["users"]:
        # Calculate total likes for this user
        total_likes = sum(post["likes"] for post in user["posts"])
        
        if total_likes > max_likes:
            max_likes = total_likes
            top_user = user["name"]
    
    return top_user, max_likes

# Alternative using max() function:
def find_most_liked_user_v2(data):
    return max(data["users"], 
               key=lambda user: sum(post["likes"] for post in user["posts"]))

top_user, likes = find_most_liked_user(data)
print(f"Most liked user: {top_user} with {likes} total likes")

# EXPLANATION:
# - Navigate nested structure: data["users"] → each user → user["posts"] → each post["likes"]
# - Sum all likes for each user across all their posts
# - Track maximum likes and corresponding user
# - Alternative uses max() with lambda for more concise solution


# CHALLENGE 6: Configuration Manager
# Create a system to manage app settings with defaults
default_config = {
    "theme": "light",
    "language": "en", 
    "notifications": True,
    "auto_save": False
}
user_config = {"theme": "dark", "auto_save": True}
# Merge configs (user settings override defaults)

# SOLUTION:
def merge_configs(defaults, user_settings):
    # Start with defaults, then update with user settings
    final_config = defaults.copy()  # Don't modify original
    final_config.update(user_settings)  # User settings override defaults
    return final_config

# Alternative using dictionary unpacking (Python 3.5+):
def merge_configs_v2(defaults, user_settings):
    return {**defaults, **user_settings}

# Alternative using | operator (Python 3.9+):
def merge_configs_v3(defaults, user_settings):
    return defaults | user_settings

result6 = merge_configs(default_config, user_config)
print(f"Final config: {result6}")

# EXPLANATION:
# - Copy defaults to avoid modifying original dictionary
# - Use .update() to merge user settings (overwrites matching keys)
# - Dictionary unpacking (**) creates new dict with merged values
# - | operator (Python 3.9+) provides cleanest syntax for merging


print("All dictionary challenges completed!")