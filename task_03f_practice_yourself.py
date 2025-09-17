# Task 3F: Dictionary Practice - Do These Yourself!
# No answers provided - practice your skills!

# PRACTICE 1: Library Book System
# Create a library system with books and borrowers
library = {
    "books": {
        "book001": {"title": "Python Programming", "author": "John Doe", "available": True, "borrower": None},
        "book002": {"title": "Web Development", "author": "Jane Smith", "available": False, "borrower": "Alice"},
        "book003": {"title": "Data Science", "author": "Bob Johnson", "available": True, "borrower": None}
    },
    "borrowers": {
        "Alice": {"email": "alice@email.com", "borrowed_books": ["book002"]},
        "Bob": {"email": "bob@email.com", "borrowed_books": []}
    }
}

# TODO: Find all available books

availability = [book["title"] for book in library["books"].values() if book["available"]==True]
print(availability)

# TODO: Find all books borrowed by a specific person

borrower = [book["borrower"] for book in library["books"].values() if book["borrower"] != None]
print(borrower)

# TODO: Add a new book to the library
library["books"]["book004"] = {
    "title": "igi",
    "author": "jemal karchkhadze",
    "available": False,
    "borrower": "kaxa kaladze"
}
print(library)


# TODO: Create a function to borrow a book (update availability and borrower info)

def borrow_a_book(book_id, borrower_name):
    if book_id not in library["books"]:
        return(f"this book {book_id}, doesnt exists")
    book = library["books"][book_id]

    if book["available"] == False:
        return(f"this book {book} is currently not available")
    if borrower_name not in library["borrowers"]:
        return f"borrower name {borrower_name}, not found"

    book["available"] = False
    book["borrower"] = borrower_name

    library["borrowers"][borrower_name]["borrowed_books"].append(book_id)
    return f"'{book['title']}' has been borrowed by {borrower_name}."

print(borrow_a_book("book003", "Bob"))
print(library["borrowers"])

# TODO: Create a function to return a book

def return_book(book_id):
    if book_id not in library["books"]:
        return f"this book {book_id}, doesnt exists in this library"
    book = library["books"][book_id]
    if book["available"]:
        return f"this book {book['title']}, is already in library"
    borrower = book["borrower"]

    book["available"] = True
    book["borrower"] = None

    if borrower in library["borrowers"]:
        library["borrowers"][borrower]["borrowed_books"].remove(book_id)

    return f"the book {book['title']}, has been returned by {borrower}"

print(return_book("book001"))
# PRACTICE 2: Restaurant Menu System
# Create a restaurant ordering system

menu = {
    "appetizers": {
        "soup": {"name": "Tomato Soup", "price": 8.99, "ingredients": ["tomato", "cream", "herbs"]},
        "salad": {"name": "Caesar Salad", "price": 12.99, "ingredients": ["lettuce", "cheese", "croutons"]}
    },
    "mains": {
        "pasta": {"name": "Spaghetti Carbonara", "price": 18.99, "ingredients": ["pasta", "eggs", "bacon"]},
        "pizza": {"name": "Margherita Pizza", "price": 16.99, "ingredients": ["dough", "tomato", "mozzarella"]}
    }
}



# TODO: Find all dishes under $15

under_15 = []

for section in menu.values():
    for dish in section.values():
        if dish["price"] < 15:
            under_15.append(dish["name"])

print(under_15)

# TODO: Find all dishes that contain "tomato"
tomato_dishes = []

for section in menu.values():
    for dish in section.values():
        if "tomato" in dish["ingredients"]:
            tomato_dishes.append(dish["name"])

print(tomato_dishes)


# TODO: Calculate the total price if someone orders soup, pasta, and pizza
total = (
    menu["appetizers"]["soup"]["price"]
    + menu["mains"]["pasta"]["price"]
    + menu["mains"]["pizza"]["price"]
)

print(f"Total price: ${total:.2f}")


# TODO: Create a function that takes an order (list of dish IDs) and calculates total

def calculate_order_tota(dish_ids):
    total = 0
    for dish_id in dish_ids:
        if dish_id in menu["appetizers"]:
            total += menu["appetizers"][dish_id]["price"]
        elif dish_id in menu["mains"]:
            total += menu["mains"][dish_id]["price"]
        else:
            print(f"dish {dish_id}, not found in this menu")
    return round(total, 2)

order = ["soup", "soup", "soup", "pizza", "pizza", "pasta"]
print(f"total price {calculate_order_tota(order)}")

# PRACTICE 3: Social Media Analytics
# Analyze social media post data

posts_data = [
    {"user": "alice", "content": "Love this weather!", "likes": 15, "comments": 3, "hashtags": ["weather", "happy"]},
    {"user": "bob", "content": "Great coding session", "likes": 8, "comments": 1, "hashtags": ["coding", "python"]},
    {"user": "alice", "content": "New recipe!", "likes": 22, "comments": 5, "hashtags": ["food", "cooking"]},
    {"user": "charlie", "content": "Weekend vibes", "likes": 12, "comments": 2, "hashtags": ["weekend", "relax"]}
]

# TODO: Find the most popular post (highest likes)
most_liked_post = max(posts_data, key=lambda post: post["likes"])
print(most_liked_post)

# TODO: Count total posts by each user

totalpost = {}

for post in posts_data:
    user = post["user"]
    if user in totalpost:
        totalpost[user] += 1
    else:
        totalpost[user] = 1
print(totalpost)

# TODO: Find all unique hashtags used

unique_hashtags = set()
for post in posts_data:
    for tag in post["hashtags"]:
        unique_hashtags.add(tag)
print(unique_hashtags)

# TODO: Calculate average likes per user
likes_by_user = {}
posts_by_user = {}

for post in posts_data:
    user = post["user"]
    likes = post["likes"]

    likes_by_user[user] = likes_by_user.get(user, 0) + likes
    posts_by_user[user] = posts_by_user.get(user, 0) + 1

average_likes = {}
for user in likes_by_user:
    average_likes[user] = likes_by_user[user] / posts_by_user[user]

print(average_likes)

# TODO: Find posts with more than 10 likes

find_posts = [posts for posts in posts_data if posts["likes"] > 10]
print(find_posts)

# PRACTICE 4: School Grade Management
# Manage student grades across multiple subjects

school_data = {
    "students": {
        "std001": {"name": "Alice", "class": "10A"},
        "std002": {"name": "Bob", "class": "10B"},
        "std003": {"name": "Charlie", "class": "10A"}
    },
    "grades": {
        "std001": {"math": 85, "english": 92, "science": 78},
        "std002": {"math": 76, "english": 88, "science": 82},
        "std003": {"math": 94, "english": 85, "science": 90}
    }
}

# TODO: Calculate GPA for each student (average of all subjects)
gpa = {}

for student_id in school_data["grades"]:
    student_name = school_data["students"][student_id]["name"]
    grades = school_data["grades"][student_id]

    average_grades = sum(grades.values()) / len(grades)
    print(f"{student_name}: {average_grades}")
    gpa[student_name] = average_grades
print(gpa)

# TODO: Find the top student in each subject

subjects = (school_data["grades"]["std001"].keys())

for subject in subjects:

    best_student = None
    highest_grade = 0
    for student_id, grades in school_data["grades"].items():
        if grades[subject] > highest_grade:
            highest_grade = grades[subject]
            best_student = student_id

    name = school_data["students"][best_student]["name"]
    print(f"Top student in {subject}: {name} with grade {highest_grade}")

# TODO: Find all students in class "10A"
find_10a = [a["name"] for a in school_data["students"].values() if a["class"] == "10A"]
print(find_10a)


# TODO: Calculate class average for each subject

class_averages = {}

subjects = list(school_data["grades"]["std001"].keys())
for subject in subjects:
    grades = [student_grades[subject] for student_grades in school_data["grades"].values()]

    average = sum(grades) / len(grades)
    print(average)
    class_averages[subject] = round(average,1)

print(class_averages)

# TODO: Find students who scored above 85 in math

over_85 = [
    school_data["students"][student_id]["name"]
    for student_id, grades in school_data["grades"].items()
    if grades["math"] > 85
]
print(over_85)

# PRACTICE 5: E-commerce Product Catalog
# Manage product inventory and categories

products = {
    "electronics": {
        "laptop": {"name": "Gaming Laptop", "price": 1299.99, "stock": 5, "rating": 4.5},
        "phone": {"name": "Smartphone", "price": 699.99, "stock": 12, "rating": 4.2}
    },
    "clothing": {
        "shirt": {"name": "Cotton T-Shirt", "price": 19.99, "stock": 50, "rating": 4.0},
        "jeans": {"name": "Blue Jeans", "price": 59.99, "stock": 25, "rating": 4.3}
    }
}

# TODO: Find all products under $100
under_100 = []
for section in products.values():
    for name in section.values():
        if name["price"] < 100:
            under_100.append(name)
print(under_100)

# TODO: Find the highest rated product in each category

highest_rate = {}

for category, items in products.items():
    best_product = None
    best_rating = 0
    for item in items.values():
        if item["rating"] > best_rating:
            best_product = item
            best_rating = item["rating"]
    highest_rate[category] = best_product

print("\nHighest rated products by category:")
for category, product in highest_rate.items():
    print(f"{category}: {product['name']} (Rating: {product['rating']})")

# TODO: Calculate total inventory value (price × stock for all products)

total_inventory = 0
for item in products.values():
    for j in item.values():
        k = j["price"] * j["stock"]
        total_inventory += k
print(f"total inventory price: {total_inventory}")


# TODO: Find products that are low in stock (less than 10 items)

less_10 = []

for i in products.values():
    for j in i.values():
        if j["stock"] < 10:
            less_10.append(j)
print(less_10)

# TODO: Create a function to search products by name (partial matching)

def SearchByName(name):
    results = []
    for i in products.values():
        for j in i.values():
            if name.lower() in j["name"].lower():
                results.append(j)
    if results:
        return results
    else:
        return f"cant find product named {name}"        

print(SearchByName("phone"))


print("Complete these practice exercises yourself - no answers provided!")