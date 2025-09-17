# Task 3: Dictionaries and Data Organization
# Work with dictionaries to organize related data

# TODO: Create a dictionary representing a person with keys: name, age, city, hobbies (list)
person = {"name":"jaba", "age":21, "city":"abasha", "hobbies":["curva", "kalatburti", "fexburti"]}

# TODO: Add a new key "occupation" 
person["occupation"] = "IT"

# TODO: Update the age by 1
person["age"] += 1

# TODO: Print each key-value pair on separate lines
for i, j in person.items():
    print(f"{i}:{j}")

# TODO: Create a list of 3 person dictionaries
person_list = [{"name": "Alice", "age": 25, "city": "Tbilisi"},
    {"name": "Bob", "age": 30, "city": "Batumi"},
    {"name": "Charlie", "age": 22, "city": "Kutaisi"}]

# TODO: Print all names from the list
for person in person_list:
    print(f"Name: {person['name']}")


# BONUS: Try these operations
# - Find the oldest person in your list
# - Count how many people have "reading" as a hobby
# - Create a new dictionary with only people over 25

oldest = max(person_list, key=lambda person: person["age"])
print(oldest)

# Count people with "reading" hobby (none in our list, but here's how)
count = sum(1 for p in person_list if "reading" in p.get("hobbies", []))
print(f"People with reading hobby: {count}")

# People over 25
over_25 = [p for p in person_list if p['age'] > 25]
print(f"People over 25: {over_25}")


print("Task 3 completed!")