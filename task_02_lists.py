# Task 2: Lists and Basic Operations
# Practice list creation, modification, and basic operations

# TODO: Create a list of 5 favorite foodsfavorite_foods = ["khinkali", "acharuli khachapuri", "lobiani", "pamidori", "kartofili"] 

# TODO: Add 2 more foods using append()
favorite_foods.append("pizza")
favorite_foods.append("burger")

# TODO: Remove one food using remove()
favorite_foods.remove("kartofili")

# TODO: Print the length of the list
print(f"Number of favorite foods: {len(favorite_foods)}")

# TODO: Print the first and last items
print(f"First food: {favorite_foods[0]}")
print(f"Last food: {favorite_foods[-1]}")

# TODO: Create a list of numbers 1-10
numbers = list(range(1, 11))

# TODO: Print only the even numbers from this list
# Remember your perfect list comprehension skills!
even_numbers = [num for num in numbers if num % 2 == 0]
print(f"Even numbers: {even_numbers}")

# BONUS: Try these operations
# - Print all foods with their index numbers
# - Create a new list with foods in reverse order
# - Check if "pizza" is in your favorite foods list

# Print all foods with their index numbers
for index, food in enumerate(favorite_foods):
    print(f"{index}: {food}")
reverse = favorite_foods[::-1]
print(reverse)

if 'pizza' in favorite_foods:
    print("pizza is in")
else:
    print("pizza isn't in")

print("Task 2 completed! Remove the # symbols and fill in your code above.")