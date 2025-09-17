# Python Classes and Objects: Object-Oriented Programming

## What are Classes and Objects?
- **Class**: A blueprint or template for creating objects
- **Object**: An instance of a class (actual thing created from the blueprint)
- Think of it like: Class = Cookie Cutter, Object = Actual Cookie

## Why Use Classes?
- Group related data (attributes) and functions (methods) together
- Create multiple instances with similar structure but different values
- Organize code better than just using functions and variables
- Model real-world things in code

## Basic Class Syntax
```python
class ClassName:
    def __init__(self, parameters):  # Constructor
        self.attribute = value
    
    def method_name(self):  # Method
        # do something
        return result
```

## Simple Example: Person Class
```python
class Person:
    def __init__(self, name, age):  # Constructor - runs when object is created
        self.name = name            # Instance attribute
        self.age = age             # Instance attribute
    
    def greet(self):               # Method
        return f"Hi, I'm {self.name} and I'm {self.age} years old"
    
    def have_birthday(self):       # Method that changes data
        self.age += 1
        return f"Happy birthday! Now I'm {self.age}"

# Creating objects (instances)
person1 = Person("Alice", 25)
person2 = Person("Bob", 30)

# Using the objects
print(person1.greet())           # "Hi, I'm Alice and I'm 25 years old"
print(person2.greet())           # "Hi, I'm Bob and I'm 30 years old"

person1.have_birthday()
print(person1.age)               # 26
```

## Car Example
```python
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.is_running = False
    
    def start(self):
        self.is_running = True
        return f"The {self.brand} {self.model} is now running"
    
    def stop(self):
        self.is_running = False
        return f"The {self.brand} {self.model} has stopped"
    
    def info(self):
        status = "running" if self.is_running else "stopped"
        return f"{self.year} {self.brand} {self.model} - {status}"

# Create car objects
my_car = Car("Toyota", "Camry", 2020)
your_car = Car("Honda", "Civic", 2019)

print(my_car.info())      # "2020 Toyota Camry - stopped"
print(my_car.start())     # "The Toyota Camry is now running"
print(my_car.info())      # "2020 Toyota Camry - running"
```

## Key Concepts

### Attributes (Data)
- Variables that belong to the object
- Each object has its own copy
- Access with `object.attribute`

### Methods (Functions)
- Functions that belong to the class
- Always have `self` as first parameter
- Can access and modify object's attributes

### Constructor (`__init__`)
- Special method that runs when object is created
- Sets up initial values for attributes
- Takes `self` plus any parameters you want

### `self` Parameter
- Refers to the current object instance
- Must be first parameter in all methods
- Used to access attributes and other methods

## Classes vs Modules (Your Confusion)
- **Classes**: Create custom data types with attributes and methods
- **Modules**: Files containing code you can import (like `import math`)
- Both help with organization, but serve different purposes

## When to Use Classes
- When you need multiple instances of similar things
- When data and functions naturally belong together
- When modeling real-world objects or concepts
- When you want to organize related functionality

Your understanding of "structure" and "reusability" is correct - classes do provide both!