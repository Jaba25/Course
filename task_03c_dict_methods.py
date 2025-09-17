# Task 3C: Dictionary Methods and Operations
# Practice all the important dictionary methods

# TODO: Create a user profile dictionary
user = {"username": "jaba123", "email": "jaba@email.com", "age": 21}

# TODO: Use .get() method to safely access keys
# Try to get "phone" key with default value "Not provided"

phone = user.get("phone", "not provided")
print(phone)

# TODO: Use .keys() to print all dictionary keys

for key in user.keys():
    print(key)

# TODO: Use .values() to print all dictionary values
for value in user.values():
    print(value)


# TODO: Use .items() to print key-value pairs
for i, j in user.items():
    print(f"{i}: {j}")

# TODO: Use .update() to add multiple keys at once
# Add: {"phone": "555-1234", "city": "Tbilisi", "country": "Georgia"}

user.update({"phone": "555-1234", "city":"Tbilisi", "country": "Georgia"})
print(user)

# TODO: Use .pop() to remove a key and get its value
# Remove the "age" key and store its value

# Your original answer:
# user.pop("age")
# print(user)

# Better version (store the popped value):
removed_age = user.pop("age")
print(f"Removed age: {removed_age}")
print(f"User after removing age: {user}")

# TODO: Use .setdefault() to add a key only if it doesn't exist
# Try to add "status": "active"

user.setdefault("status", "active")
print(user)


# TODO: Create a copy of the dictionary using .copy()

user_copy=user.copy()
print(user_copy)
# TODO: Clear all items from the copy using .clear()
user_copy.clear()
print(f"After clearing: {user_copy}")  # Should print empty dict: {}


# PRACTICE: Dictionary comprehension
# Create a dictionary of squares: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

squares = {x: x**2 for x in range (1,6)}
print(squares)

# PRACTICE: Merge two dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
# Merge them into one dictionary

dict3 = dict1 | dict2
print(dict3)


print("Task 3C completed!")