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
## Po
lymorphism in Python

### What is Polymorphism?
- **Polymorphism** means "many forms" - same method name, different behaviors
- Different classes can have methods with the same name that do different things
- You can treat different objects the same way if they have the same methods

### Why is Polymorphism Useful?
- Write code that works with multiple types of objects
- Add new classes without changing existing code
- Makes code more flexible and extensible

### Simple Polymorphism Example
```python
class Dog:
    def make_sound(self):
        return "Woof!"
    
    def move(self):
        return "Running on four legs"

class Cat:
    def make_sound(self):
        return "Meow!"
    
    def move(self):
        return "Sneaking quietly"

class Bird:
    def make_sound(self):
        return "Tweet!"
    
    def move(self):
        return "Flying in the sky"

# Polymorphism in action - same method names, different behaviors
animals = [Dog(), Cat(), Bird()]

for animal in animals:
    print(animal.make_sound())  # Each animal makes different sound
    print(animal.move())        # Each animal moves differently
```

### Polymorphism with Inheritance
```python
class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    
    def start_engine(self):
        return f"{self.brand} engine starting..."

class Car(Vehicle):
    def start_engine(self):  # Override parent method
        return f"{self.brand} car engine purring to life"

class Motorcycle(Vehicle):
    def start_engine(self):  # Override parent method
        return f"{self.brand} motorcycle engine roaring!"

class Boat(Vehicle):
    def start_engine(self):  # Override parent method
        return f"{self.brand} boat engine chugging to start"

# Polymorphism - same method call, different results
vehicles = [
    Car("Toyota"),
    Motorcycle("Harley"),
    Boat("Yamaha")
]

for vehicle in vehicles:
    print(vehicle.start_engine())  # Each vehicle starts differently
```

### Real-World Example: Shape Calculator
```python
class Shape:
    def area(self):
        pass  # Base method - will be overridden
    
    def perimeter(self):
        pass  # Base method - will be overridden

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius

class Triangle(Shape):
    def __init__(self, base, height, side1, side2, side3):
        self.base = base
        self.height = height
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3
    
    def area(self):
        return 0.5 * self.base * self.height
    
    def perimeter(self):
        return self.side1 + self.side2 + self.side3

# Polymorphism - calculate areas for different shapes
shapes = [
    Rectangle(5, 3),
    Circle(4),
    Triangle(6, 4, 5, 5, 6)
]

total_area = 0
for shape in shapes:
    area = shape.area()  # Same method call, different calculations
    print(f"Area: {area}")
    total_area += area

print(f"Total area of all shapes: {total_area}")
```

### Duck Typing (Python's Special Polymorphism)
- "If it walks like a duck and quacks like a duck, it's a duck"
- Objects don't need to inherit from same class
- They just need to have the same methods

```python
class Duck:
    def quack(self):
        return "Quack!"
    
    def fly(self):
        return "Flying like a duck"

class Airplane:
    def quack(self):  # Airplane can "quack" (make noise)
        return "Jet engine noise!"
    
    def fly(self):
        return "Flying like a plane"

class Robot:
    def quack(self):
        return "Beep boop quack!"
    
    def fly(self):
        return "Flying with rockets"

# Duck typing - if it has quack() and fly(), treat it like a "duck"
def make_it_fly_and_quack(thing):
    print(thing.quack())
    print(thing.fly())

# All these work even though they're different classes
things = [Duck(), Airplane(), Robot()]

for thing in things:
    make_it_fly_and_quack(thing)
```

### Key Benefits of Polymorphism
1. **Flexibility**: Same code works with different object types
2. **Extensibility**: Add new classes without changing existing code
3. **Maintainability**: Less code duplication
4. **Abstraction**: Focus on what objects do, not how they do it

### When to Use Polymorphism
- When you have multiple classes that should behave similarly
- When you want to process different types of objects the same way
- When building systems that need to be easily extended
- When creating interfaces or APIs that work with multiple types

Polymorphism is one of the most powerful features of object-oriented programming - it makes your code more flexible and easier to extend!