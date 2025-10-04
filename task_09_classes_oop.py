# Task 9: Classes and Object-Oriented Programming
# Learn to create and use classes in Python

print("=== Task 9: Classes and OOP ===\n")

# TODO: Create a simple Person class
class Person:
    """A simple Person class to demonstrate basic OOP concepts"""
    
    def __init__(self, name, age):
        """Initialize a Person with name and age"""
        self.name = name
        self.age = age
    
    def introduce(self):
        """Return a greeting message"""
        return f"Hello i am {self.name}, and i am {self.age} years old"
    
    def have_birthday(self):
        """Increase age by 1"""
        self.age += 1
        return f"I have birthday today and i become {self.age} years old"
    
    def is_adult(self):
        """Return True if person is 18 or older"""
        # CHANGED: Fixed logic - should be >= 18, and return False for else case
        if self.age >= 18:
            return True
        else:
            return False


# Test the Person class
print("Testing Person class:")
# Your code here - create Person objects and test methods

person1 = Person("jaba", 21)
person2 = Person("saba", 12)

print(person1.introduce())
print(person2.introduce())

person1.have_birthday()
print(person1.age)

print(person1.is_adult())
print(person2.is_adult())
print()

# TODO: Create a BankAccount class with encapsulation
class BankAccount:
    """A BankAccount class demonstrating encapsulation"""
    
    def __init__(self, account_holder, initial_balance=0):
        """Initialize account with holder name and balance"""
        # CHANGED: Fixed typo - "accound" should be "account"
        self.account_holder = account_holder
        self.__balance = initial_balance
    def deposit(self, amount):
        """Deposit money to account"""
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}, New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive")
    
    def withdraw(self, amount):
        """Withdraw money from account"""
        # Your code here - subtract amount if sufficient funds
        # Return success/failure message
        if amount <= 0:
            print("withdrawal amount must be positive")
            return False
        if self.__balance >= amount:
            self.__balance -= amount
            print(f"withdrew {amount}. New balance: {self.__balance}")
            return True
        else:
            print("Insufficient funds.")
            return False
    
    def get_balance(self):
        """Get current balance"""
        return self.__balance
    def get_account_info(self):
        """Get account information"""
        # CHANGED: Fixed typo - should use self.account_holder (not accound_holder)
        return f"{self.account_holder}, your balance is {self.__balance}"

# Test the BankAccount class
print("Testing BankAccount class:")
# Your code here - create account, test deposits/withdrawals

acc = BankAccount("jaba", 100000)
acc.deposit(50)
acc.withdraw(30)
print(acc.get_balance())
print(acc.get_account_info())

print()

# TODO: Create a Student class that inherits from Person
class Student(Person):
    """A Student class that inherits from Person"""
    
    def __init__(self, name, age, student_id, major):
        """Initialize Student with Person attributes plus student-specific ones"""
        # Your code here - call parent constructor and set student attributes
        super().__init__(name, age)
        self.student_id = student_id
        self.major = major
        self.grades = []
    
    def add_grade(self, grade):
        """Add a grade to the student's record"""
        # Your code here - add grade to grades list
        try:
            if 0 <= grade <= 100:
                self.grades.append(grade)
                print(f"grade added")
            else:
                print("Grade must be between 0 and 100")
        except TypeError:
            print("invalid grade type. Must be a number.")
    def get_average_grade(self):
        """Calculate and return average grade"""
        # Your code here - calculate average of grades
        if not self.grades:
            return "No grades available."
        average_grade = sum(self.grades) / len(self.grades)
        return f"this is average grade: {average_grade:.2f}"
    
    def introduce(self):
        """Override parent's introduce method"""
        # Your code here - return student-specific introduction
        return f"Hi, i'm {self.name}, {self.age} years old, majoring in {self.major}"

# Test the Student class
print("Testing Student class (inheritance):")
# Your code here - create Student objects and test methods
student1 = Student("Alice", 20, "S12345", "Computer Science")
student1.add_grade(85)
student1.add_grade(92)
print(student1.get_average_grade())  
print(student1.introduce())
print()

# TODO: Create a Library class to manage books
class Book:
    """A Book class"""
    
    def __init__(self, title, author, isbn):
        """Initialize book with title, author, and ISBN"""
        # Your code here
        self.title = title
        self.author = author
        self.isbn = isbn
    
    def __str__(self):
        """String representation of book"""
        # Your code here - return formatted book info
        return f"The book title {self.title}, author is {self.author}, and ISBN {self.isbn}"

class Library:
    """A Library class to manage books"""
    
    def __init__(self, name):
        """Initialize library with name and empty book collection"""
        # Your code here
        self.name = name
        self.library = []
    
    def add_book(self, book):
        """Add a book to the library"""
        # Your code here
        self.library.append(book)
        print(f"Book '{book.title}' added to {self.name} library ")
    
    def remove_book(self, isbn):
        """Remove a book by ISBN"""
        # CHANGED: Fixed logic - print "not found" message only once, outside the loop
        for book in self.library:
            if book.isbn == isbn:
                self.library.remove(book)
                print(f"Book '{book.title}' removed from library")
                return True
        # CHANGED: Fixed typo "sibn" should be "isbn"
        print(f"No book found with isbn {isbn}")
        return False    
    def find_book(self, title):
        """Find a book by title"""
        # Your code here
        found_books = [book for book in self.library if book.title.lower() == title.lower()]

        if found_books:
            for book in found_books:
                print(book)
            return found_books
        else:
            print(f"No book found with title '{title}'")
            return []
    def list_books(self):
        """List all books in the library"""
        # Your code here
        if not self.library:
            print("No books in the library.")
        else:
            print(f"Books in {self.name} library:")
            for book in self.library:
                print(book)

# Test the Library system
print("Testing Library system:")
# Your code here - create library, add books, test methods
b1 = Book("1984", "George Orwell", "123456")
b2 = Book("Python 101", "John Doe", "987654")
lib = Library("Central")
lib.add_book(b1)
lib.add_book(b2)

lib.list_books()
lib.find_book("1984")
lib.remove_book("123456")
lib.list_books()

print()

# BONUS CHALLENGES:
print("=== Bonus Challenges ===")

# TODO: Create a Vehicle hierarchy with polymorphism
class Vehicle:
    """Base Vehicle class"""
    
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    
    def start_engine(self):
        """Start the vehicle engine"""
        # Your code here - return generic message
        self.is_running = True
        return f"the {self.make}, {self.model} is running"
    
    def stop_engine(self):
        """Stop the vehicle engine"""
        # Your code here
        self.is_running = False
        return f"the {self.make}, {self.model} is Stopped"

class Car(Vehicle):
    """Car class inheriting from Vehicle"""
    
    def __init__(self, make, model, year, doors):
        # Your code here - call parent constructor
        super().__init__(make, model, year)
        self.doors = doors
    
    def start_engine(self):
        """Override start_engine for car-specific behavior"""
        # CHANGED: Made car-specific message to show polymorphism
        self.is_running = True
        return f"Car {self.make} {self.model} engine purring to life with {self.doors} doors"
class Motorcycle(Vehicle):
    """Motorcycle class inheriting from Vehicle"""
    
    def __init__(self, make, model, year, engine_size):
        # Your code here
        super().__init__(make,model,year)
        self.engine_size = engine_size
    
    def start_engine(self):
        """Override start_engine for motorcycle-specific behavior"""
        # CHANGED: Made motorcycle-specific message to show polymorphism
        self.is_running = True
        return f"Motorcycle {self.make} {self.model} engine roaring with {self.engine_size}cc power!"

# Test polymorphism
print("Testing Vehicle polymorphism:")
# Your code here - create different vehicles and test polymorphism
vehicles = [
    Car("Toyota", "Camry", 2020, 4),
    Motorcycle("Yamaha", "R1", 2021, 1000),
    Vehicle("Generic", "Truck", 2015)
]

for v in vehicles:
    print(v.start_engine())  # polymorphic call
    print(v.stop_engine())
    print("-" * 50)

# TODO: Create a simple game character system
class GameCharacter:
    """Base game character class"""
    
    def __init__(self, name, health=100):
        # CHANGED: Added attack power and max health for better game mechanics
        self.name = name
        self.__hp = health
        self.__max_hp = health
        self.attack_power = 20  # Base attack damage
    
    def attack(self, target):
        """Attack another character"""
        # CHANGED: Fixed logic - target should be another GameCharacter object, not a number
        if not isinstance(target, GameCharacter):
            return "Invalid target - must be a GameCharacter"
        
        if not target.is_alive():
            return f"{target.name} is already dead!"
        
        # Deal damage to target
        damage_dealt = target.take_damage(self.attack_power)
        return f"{self.name} attacks {target.name} for {self.attack_power} damage! {damage_dealt}"
    
    def take_damage(self, damage):
        """Take damage from an attack"""
        # CHANGED: Fixed logic - actually reduce HP and handle death properly
        if damage < 0:
            return "Damage cannot be negative"
        
        self.__hp -= damage
        if self.__hp <= 0:
            self.__hp = 0  # Don't go below 0
            return f"{self.name} takes {damage} damage and dies!"
        else:
            return f"{self.name} takes {damage} damage and has {self.__hp} HP left"
    
    def is_alive(self):
        """Check if character is still alive"""
        # CHANGED: Return boolean instead of string for better programming practice
        return self.__hp > 0
    
    def get_health(self):
        """Get current health"""
        return self.__hp
    
    def heal(self, amount):
        """Heal the character"""
        if amount < 0:
            return "Heal amount cannot be negative"
        
        old_hp = self.__hp
        self.__hp = min(self.__hp + amount, self.__max_hp)  # Don't exceed max HP
        healed = self.__hp - old_hp
        return f"{self.name} heals for {healed} HP and now has {self.__hp} HP"

class Warrior(GameCharacter):
    """Warrior character with high attack"""
    
    def __init__(self, name):
        # COMPLETED: Set warrior-specific stats - high health, high attack
        super().__init__(name, health=120)  # More health than base
        self.attack_power = 30  # Higher attack than base (20)
        self.armor = 5  # Damage reduction
    
    def special_attack(self, target):
        """Warrior's special attack"""
        # COMPLETED: Powerful attack that does double damage
        if not isinstance(target, GameCharacter):
            return "Invalid target - must be a GameCharacter"
        
        if not target.is_alive():
            return f"{target.name} is already dead!"
        
        special_damage = self.attack_power * 2  # Double damage
        damage_dealt = target.take_damage(special_damage)
        return f"{self.name} uses POWER STRIKE on {target.name} for {special_damage} damage! {damage_dealt}"
    
    def take_damage(self, damage):
        """Override to apply armor reduction"""
        # ADDED: Armor reduces incoming damage
        reduced_damage = max(1, damage - self.armor)  # Minimum 1 damage
        return super().take_damage(reduced_damage)

class Mage(GameCharacter):
    """Mage character with magic abilities"""
    
    def __init__(self, name):
        # COMPLETED: Set mage-specific stats - lower health, normal attack, but has mana
        super().__init__(name, health=80)  # Less health than base
        self.attack_power = 15  # Lower physical attack
        self.mana = 50  # Magic points
        self.max_mana = 50
    
    def cast_spell(self, target):
        """Mage's spell casting"""
        # COMPLETED: Magic attack that uses mana
        if self.mana < 10:
            return f"{self.name} doesn't have enough mana to cast a spell!"
        
        if not isinstance(target, GameCharacter):
            return "Invalid target - must be a GameCharacter"
        
        if not target.is_alive():
            return f"{target.name} is already dead!"
        
        self.mana -= 10  # Cost mana
        spell_damage = 25  # Magic damage
        damage_dealt = target.take_damage(spell_damage)
        return f"{self.name} casts FIREBALL on {target.name} for {spell_damage} magic damage! {damage_dealt} (Mana: {self.mana}/{self.max_mana})"
    
    def restore_mana(self, amount):
        """Restore mana"""
        old_mana = self.mana
        self.mana = min(self.mana + amount, self.max_mana)
        restored = self.mana - old_mana
        return f"{self.name} restores {restored} mana and now has {self.mana} mana"

# Test game character system
print("\nTesting Game Character system:")
# COMPLETED: Full combat simulation showing all game mechanics

# Create different character types
hero = Warrior("Aragorn")
villain = Mage("Dark Wizard")
monster = GameCharacter("Orc", health=60)

print("=== Character Creation ===")
print(f"Hero: {hero.name} - HP: {hero.get_health()}, Attack: {hero.attack_power}, Armor: {hero.armor}")
print(f"Villain: {villain.name} - HP: {villain.get_health()}, Attack: {villain.attack_power}, Mana: {villain.mana}")
print(f"Monster: {monster.name} - HP: {monster.get_health()}, Attack: {monster.attack_power}")

print("\n=== Combat Simulation ===")

# Round 1: Hero attacks Monster
print("Round 1:")
print(hero.attack(monster))
print(f"Monster health: {monster.get_health()}")

# Round 2: Villain casts spell on Hero
print("\nRound 2:")
print(villain.cast_spell(hero))
print(f"Hero health: {hero.get_health()}")

# Round 3: Monster attacks Villain
print("\nRound 3:")
print(monster.attack(villain))
print(f"Villain health: {villain.get_health()}")

# Round 4: Hero uses special attack on Monster
print("\nRound 4:")
print(hero.special_attack(monster))
print(f"Monster health: {monster.get_health()}")
print(f"Monster alive: {monster.is_alive()}")

# Round 5: Villain tries to cast spell but might be low on mana
print("\nRound 5:")
print(villain.cast_spell(hero))
print(f"Villain mana: {villain.mana}/{villain.max_mana}")

# Healing demonstration
print("\n=== Healing Demo ===")
print(f"Hero health before healing: {hero.get_health()}")
print(hero.heal(20))

# Mana restoration
print(f"Villain mana before restoration: {villain.mana}")
print(villain.restore_mana(15))

print("\n=== Final Status ===")
characters = [hero, villain, monster]
for char in characters:
    status = "ALIVE" if char.is_alive() else "DEAD"
    print(f"{char.name}: {char.get_health()} HP - {status}")

# Demonstrate polymorphism - same method call, different behaviors
print("\n=== Polymorphism Demo ===")
print("All characters attack the monster:")
for char in [hero, villain]:
    if char.is_alive() and monster.is_alive():
        print(char.attack(monster))

print("\nTask 9 completed!")

# HINTS:
# - Use __init__ method for constructors
# - Use self to refer to instance variables
# - Use super() to call parent class methods
# - Use underscore prefix (_variable) for "private" attributes
# - Override methods in child classes for different behavior
# - Use __str__ method for string representation
# - Remember to test all your classes and methods!