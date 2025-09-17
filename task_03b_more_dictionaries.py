# Task 3B: More Dictionary Practice
# Advanced dictionary operations and real-world scenarios

# TODO: Create a student gradebook dictionary
# Structure: {"student_name": [grade1, grade2, grade3, ...]}
student_gradebook = {"jaba": [95, 96, 99, 100, 85], "kako": [79,95,68,98,99], "nika": [99,54,34,98,65]}

# TODO: Calculate and print the average grade for each student
for i, j in student_gradebook.items():
    print(f"{i}:{sum(j)/len(j)}")


# TODO: Find the student with the highest average grade
highest = max(student_gradebook, key=lambda x: sum(student_gradebook[x]) / len(student_gradebook[x]))
print(f"max grade student {highest}")


# TODO: Create a dictionary to count letter frequency in a word
# Example: "hello" -> {"h": 1, "e": 1, "l": 2, "o": 1}
word = "programming"
letters = {}

for letter in word:
    if letter in letters:
        letters[letter] += 1
    else:
        letters[letter] = 1
print(letters)


# TODO: Create an inventory system for a store
# Structure: {"item_name": {"price": 10.99, "quantity": 50, "category": "electronics"}}
# Add at least 5 different items
inventory = {
    "nayini": {"price": 1.50, "quantity": 150, "category": "freezed"},
    "nutela": {"price": 9.99, "quantity": 50, "category": "chocolate"},
    "nataxtari": {"price": 3.50, "quantity": 10, "category": "lemonade"},
    "chicken": {"price": 11.70, "quantity": 550, "category": "meat"},
    "orbit": {"price": 1.99, "quantity": 590, "category": "gum"}
}


# TODO: Find all items under $20

# Your original answer:
# under_20 = {p for p in inventory if p["price"]<20}
# price(f"price under 20 {under_20}")

# Fixed version:
under_20 = {name: details for name, details in inventory.items() if details["price"] < 20}
print(f"Items under $20: {under_20}")

# What I changed and why:
# 1. "{p for p in inventory}" -> "{name: details for name, details in inventory.items()}"
#    - You were trying to access p["price"] but p is just the key (string)
#    - Need .items() to get both name and details dictionary
# 2. "price(f"...")" -> "print(f"...")"
#    - Typo: should be print(), not price()
# 3. Dictionary comprehension now creates {name: details} pairs for items under $20


# TODO: Calculate total value of inventory (price * quantity for all items)
# Your original answer:
# total_value = sum(item["price"] * item("quantity") for item in inventory)
# print(total_value)

# Fixed version:
total_value = sum(details["price"] * details["quantity"] for details in inventory.values())
print(f"Total inventory value: ${total_value:.2f}")

# What I changed and why:
# 1. "for item in inventory" -> "for details in inventory.values()"
#    - inventory gives you keys, inventory.values() gives you the dictionaries
# 2. "item("quantity")" -> "details["quantity"]"
#    - Use square brackets [] for dictionary access, not parentheses ()
# 3. Added better formatting with f-string and .2f for 2 decimal places


# TODO: Group items by category
# Your original answer:
# grouped = {}
# for item in inventory:
#     category = item["category"]
#     if category not in grouped:
#         grouped[category] = []
#     grouped[category].append[item]
# print(grouped)

# Fixed version:
grouped = {}
for item_name, details in inventory.items():
    category = details["category"]
    if category not in grouped:
        grouped[category] = []
    grouped[category].append(item_name)
print(f"Items grouped by category: {grouped}")

# What I changed and why:
# 1. "for item in inventory" -> "for item_name, details in inventory.items()"
#    - When you loop through a dictionary, you get keys, not values
#    - Need .items() to get both key and value
# 2. "item["category"]" -> "details["category"]" 
#    - "item" was just the key (string), not the dictionary with price/quantity/category
# 3. ".append[item]" -> ".append(item_name)"
#    - Use parentheses (), not brackets [] for function calls
#    - Append the item name, not the whole details dictionary



# BONUS CHALLENGES:
# - Update inventory when items are "sold" (reduce quantity)
# - Find the most expensive item in each category
# - Create a shopping cart system that calculates total cost

# Your original answer:
# def sell_item(item_name, quantity_sold):
#     if item_name in inventory:
#         if inventory[item_name]["quantity"] >= quantity_sold:
#             inventory[item_name]["quantity"] -= 1  # You wrote -= 1 instead of -= quantity_sold
#             print(f"{item_name}, sold {quantity_sold} cali")
#         else:
#             print("not enough stock")
#     else:
#         print(f"{item_name} not fond")  # Small typo: "fond" -> "found"

# Fixed version:
def sell_item(item_name, quantity_sold):
    if item_name in inventory:
        if inventory[item_name]["quantity"] >= quantity_sold:
            inventory[item_name]["quantity"] -= quantity_sold  # Subtract the actual quantity sold
            print(f"Sold {quantity_sold} {item_name}(s). Remaining: {inventory[item_name]['quantity']}")
        else:
            print(f"Not enough stock! Only {inventory[item_name]['quantity']} available")
    else:
        print(f"{item_name} not found in inventory")

sell_item("nutela", 5)
sell_item("kakao", 10)

# Your original answer:
# most_expensive_by_category = {}
# for category in grouped:
#     most_expensive_item = max(grouped[category], key=lambda item: item["price"])
#     most_expensive_by_category[category] = most_expensive_item
# print(most_expensive_by_category)

# Fixed version:
most_expensive_by_category = {}
for category in grouped:
    # grouped[category] contains item names, not item dictionaries
    # So we need to look up the price in inventory
    most_expensive_item = max(grouped[category], key=lambda item_name: inventory[item_name]["price"])
    most_expensive_by_category[category] = {
        "item": most_expensive_item,
        "price": inventory[most_expensive_item]["price"]
    }
print(f"Most expensive by category: {most_expensive_by_category}")

# What I changed and why:
# - grouped[category] contains item names (strings), not dictionaries
# - Need to use inventory[item_name]["price"] to get the actual price
# - Added more detailed output showing both item name and price

# Bonus 3: Shopping cart system (completed for you)
cart = {}  # {"item_name": quantity_in_cart}

def add_to_cart(item_name, quantity):
    """Add item to cart or increase quantity if already in cart"""
    if item_name in inventory:
        if inventory[item_name]["quantity"] >= quantity:
            if item_name in cart:
                cart[item_name] += quantity  # Add to existing quantity
            else:
                cart[item_name] = quantity   # New item in cart
            print(f"Added {quantity} {item_name}(s) to cart")
        else:
            print(f"Sorry, only {inventory[item_name]['quantity']} {item_name}(s) available")
    else:
        print(f"{item_name} not found in inventory")

def calculate_cart_total():
    """Calculate total cost of items in cart"""
    total = 0
    print("\n--- Cart Summary ---")
    for item_name, quantity in cart.items():
        item_price = inventory[item_name]["price"]
        item_total = item_price * quantity
        total += item_total
        print(f"{item_name}: {quantity} x ${item_price:.2f} = ${item_total:.2f}")
    print(f"Total: ${total:.2f}")
    return total

def checkout():
    """Complete purchase: update inventory and clear cart"""
    if not cart:
        print("Cart is empty!")
        return
    
    total = calculate_cart_total()
    print(f"\nProcessing checkout for ${total:.2f}...")
    
    # Update inventory (reduce quantities)
    for item_name, quantity in cart.items():
        inventory[item_name]["quantity"] -= quantity
        print(f"Updated {item_name} inventory: {inventory[item_name]['quantity']} remaining")
    
    # Clear cart
    cart.clear()
    print("Checkout complete! Cart cleared.")

# Test the shopping cart system:
print("\n=== Testing Shopping Cart System ===")
add_to_cart("nutela", 2)
add_to_cart("nayini", 5)
add_to_cart("orbit", 10)
calculate_cart_total()
checkout()



print("Task 3B completed!")