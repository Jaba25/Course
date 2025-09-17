# PROJECT: Restaurant Management System
# Combine all your Python skills: dictionaries, functions, loops, control flow

# Restaurant data (you can modify this)
restaurant = {
    "menu": {
        "appetizers": {
            "soup": {"name": "ბორში", "price": 8.50, "available": True},
            "salad": {"name": "ქართული სალათი", "price": 12.00, "available": True}
        },
        "mains": {
            "khinkali": {"name": "ხინკალი", "price": 15.00, "available": True},
            "khachapuri": {"name": "ხაჭაპური", "price": 18.00, "available": True},
            "mtsvadi": {"name": "მწვადი", "price": 25.00, "available": True}
        },
        "drinks": {
            "lemonade": {"name": "ლიმონათი", "price": 4.00, "available": True},
            "wine": {"name": "ღვინო", "price": 15.00, "available": True}
        }
    },
    "orders": [],  # Will store all orders
    "daily_revenue": 0.0
}

# TODO: Create these functions using your skills:

# FUNCTION 1: Display menu (use dictionaries + loops)
def display_menu():
    """Display all available menu items by category"""
    # Hint: Loop through restaurant["menu"] categories
    # For each category, loop through items and show name, price
    # Only show items where "available" is True
    
    menu = {}
    
    for i,j in restaurant["menu"].items():
        for name, price in j.items():
            if i not in menu:
                menu[i] = []
            if price["available"] == True:
                menu[i].append((name, price["price"], price["available"]))
    print(menu) 
#display_menu()
# FUNCTION 2: Take customer order (use input + validation + lists)
def take_order():
    """Take a customer order and return order details"""
    # Hint: 
    # - Ask customer name
    # - Show menu using display_menu()
    # - Let customer add items to their order (use while loop)
    # - Validate that items exist and are available
    # - Return dictionary with customer info and items ordered

    a = input("What's your name: ")
    print(f"Welcome to our restaurant {a}")
    print(display_menu())

    order = []
    menu = []
    exits = ["q", "exit", "order", "ok"]
    for i,j in restaurant["menu"].items():
        for name, info in j.items():
            if info["available"] == True:
                menu.append(name)
    while True:
        b = input("Choose something from our menu: ")
        while True:
            if b in menu:
                order.append(b)
                b = input("Choose other one or make order: ")
            else:
                break
        if b in exits:
            print("Thanks for order")
            break
        else:
            print("Please choose correct thing")
    print(order)

    customer_and_order = {}
    customer_and_order[a] = order
    print(customer_and_order)
    return customer_and_order

#take_order()
# FUNCTION 3: Calculate order total (use functions + math)
def calculate_total(order_items):
    """Calculate total price for an order"""
    # Hint: Loop through order_items, find each item's price, sum them up
    # Don't forget to handle items that might not exist
    total = 0
    customer_name = list(order_items.keys())[0]
    items_ordered = order_items[customer_name]

    for item in items_ordered:
        found = False
        for category, menu_items in restaurant["menu"].items():
            if item in menu_items and menu_items[item].get("available"):
                total += menu_items[item]["price"]
                found = True
                break
        if not found:
            print(f" Item '{item}' not found or unavailable.")

    print(f"\nTotal for {customer_name}: ${total}")
    return total
                
order_data = take_order()  
total_price = calculate_total(order_data)             
      

# FUNCTION 4: Process payment (use control flow + validation)
def process_payment(total_amount):
    """Handle payment processing with validation"""
    # Hint:
    # - Show total amount
    # - Ask for payment amount
    # - Validate payment is enough
    # - Calculate and return change
    # - Use try/except for invalid input
    balance = 30
    pay = ["ok", "pay", "order", "accept"]
    cancel = ["no", "cancel", "exit", "quit"]

    while True:
        a = input(f"payment accepting for {total_amount}, type 'ok', for accept and 'cancel' for decline: ").strip().lower()

        if a in cancel:
            print("Payment cancelled.")
            return False
        elif a not in pay:
            print("Invalid input. Please type 'ok' to pay or 'cancel' to cancel.")
            continue

        try:
            if a in pay:
                if balance<total_price:
                    print(f"you haven't enogh money on balance. your balance is {balance}, and total amount is {total_amount}")
                    return False
                else:
                    change = balance - total_amount
                    print(f"Accepted, now your balance is {change}")
                    return True
            else:
                print("please, accept or decline")
        except ValueError:
            print("value error! please input in correct way")
    

    
process_payment(total_price)
# FUNCTION 5: Generate receipt (use string formatting + functions)
def generate_receipt(customer_name, order_items, total, payment, change):
    """Generate and display a formatted receipt"""
    # Hint: Create a nice formatted receipt showing:
    # - Restaurant name
    # - Customer name
    # - Items ordered with prices
    # - Total, payment, change
    # - Thank you message
    pass

# FUNCTION 6: Update restaurant data (use dictionaries + lists)
def save_order(order_data):
    """Save order to restaurant records and update revenue"""
    # Hint:
    # - Add order to restaurant["orders"] list
    # - Add total to restaurant["daily_revenue"]
    # - Maybe mark items as unavailable if needed
    pass

# FUNCTION 7: Show daily summary (use data analysis)
def show_daily_summary():
    """Display daily sales summary"""
    # Hint:
    # - Show total orders count
    # - Show total revenue
    # - Show most popular items
    # - Use your dictionary and list skills
    pass

# MAIN PROGRAM: Restaurant operation (use all functions + menu system)
def run_restaurant():
    """Main program that runs the restaurant system"""
    print("🍽️  კეთილი იყოს თქვენი მობრძანება ჩვენს რესტორანში! 🍽️")
    
    while True:
        print("\n" + "="*50)
        print("რა გსურთ?")
        print("1. მენიუს ნახვა")
        print("2. შეკვეთის მიღება")
        print("3. დღიური ანგარიშის ნახვა")
        print("4. რესტორნის დახურვა")
        print("="*50)
        
        choice = input("აირჩიეთ ოფცია (1-4): ")
        
        if choice == "1":
            display_menu()
        elif choice == "2":
            # TODO: Complete the order process
            # 1. Take order using take_order()
            # 2. Calculate total using calculate_total()
            # 3. Process payment using process_payment()
            # 4. Generate receipt using generate_receipt()
            # 5. Save order using save_order()
            pass
        elif choice == "3":
            show_daily_summary()
        elif choice == "4":
            print("მადლობა! კარგი დღე გქონდეთ! 👋")
            break
        else:
            print("❌ არასწორი არჩევანი! გთხოვთ აირჩიოთ 1-4")

# TODO: Your tasks:
# 1. Implement all the functions above
# 2. Complete the main program logic in run_restaurant()
# 3. Test your system with different scenarios
# 4. Add error handling where needed
# 5. Make it user-friendly with good messages

# BONUS CHALLENGES:
# - Add ability to modify menu items
# - Add customer loyalty points system
# - Add table reservation system
# - Save data to file so it persists between runs
# - Add admin panel for restaurant management

if __name__ == "__main__":
    # Uncomment this line when you're ready to test:
    # run_restaurant()
    print("Restaurant system ready! Implement the functions and uncomment run_restaurant() to start!")