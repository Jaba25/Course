# Python Dictionaries: Key-Value Data Storage

## What are Dictionaries?
- Store data as key-value pairs
- Keys must be unique and immutable (strings, numbers, tuples)
- Values can be any data type
- Mutable - can be changed after creation

## Creating Dictionaries
```python
# Empty dictionary
a = {}
empty_dict = dict()

# Dictionary with initial data
car = {"brand": "Toyota", "model": "Camry", "year": 2020}
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}
```

## Accessing Values
```python
car = {"brand": "Toyota", "model": "Camry"}

# Access by key
brand = car["brand"]        # "Toyota"
model = car.get("model")    # "Camry" (safer method)

# get() with default value
color = car.get("color", "Unknown")  # "Unknown" if key doesn't exist
```

## Adding/Modifying Values
```python
car = {"brand": "Toyota"}

# Add new key-value pair
car["model"] = "Camry"      # {"brand": "Toyota", "model": "Camry"}

# Modify existing value
car["brand"] = "Honda"      # {"brand": "Honda", "model": "Camry"}
```

## When to Use Dictionaries
- When you need to look up values by a unique identifier (key)
- Storing related information about an entity (like person details)
- Counting occurrences of items
- Mapping relationships between data
- When you need fast lookups by key

## Key Syntax Points
- Use colons `:` to separate key from value
- Use commas `,` to separate pairs
- Keys in quotes if they're strings: `{"name": "Alice"}`