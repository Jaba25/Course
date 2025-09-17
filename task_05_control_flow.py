# Task 5: Control Structures and Logic
# Practice if/else statements and loops

# TODO: Write a program that checks if a number is positive, negative, or zero
a = int(input("შეიყვანე რიცხვი: "))
if a < 0:
    print("a უარყოფითია")
elif a == 0:
    print("a 0 ის ტოლია")
else:
    print (f"a დადებითია")
# # TODO: Create a for loop that prints numbers 1-10
# Your original: range(1,10) prints 1-9
# Fixed to print 1-10:
for i in range(1,11):  # range(1,11) gives 1,2,3...10
    print(i)

# TODO: Create a while loop that counts down from 10 to 1
a = 10
while a>0:
    print(a)
    a-=1

# TODO: Write a program that finds all numbers divisible by 3 in range 1-30
for i in range(1,30):
    if i%3==0:
        print(i)

# TODO: Create a simple guessing game (user guesses a number 1-10)
a= int(input("შეიყვანე რიცხვი 1დან 10მდე: "))
import random
b = random.randint(1,10)
while a != b:
    print("არასწორია")
    a= int(input("შეიყვანე რიცხვი 1დან 10მდე: "))
if a==b:
    print(f"სწორია ეს რიცხვი იყო {a}")

# TODO: Write a program that prints the multiplication table for a given number
a = int(input("შეიყვანე რიცხვი: "))
for i in range(1,11):
    b = a*i
    print(b)


# TODO: Create a program that finds the factorial of a number using a loop
# Your original had a logic issue - you were modifying c while using it in range
# Fixed version:
c = int(input("შეიყვანე რიცხვი: "))
factorial = 1  # Start with 1 for multiplication
for i in range(1, c + 1):  # Include c in the range
    factorial *= i
print(f"Factorial of {c} is: {factorial}")

# What I changed and why:
# - Used separate variable 'factorial' instead of modifying 'c'
# - Used range(1, c + 1) to include the number itself
# - Started with factorial = 1 (not 0, since 0 * anything = 0)

# BONUS CHALLENGES:
# - Create nested loops (loop inside a loop)
# - Use break and continue statements
# - Create a program that validates user input until it's correct
# - Build a simple menu system with multiple options

for i in range(1,10):
    for j in range(1,10):
        print(i*j)

# Your original examples didn't demonstrate break/continue well
# Better examples:

# Break example - exit loop early
for i in range(1, 10):
    if i == 5:
        print("Found 5, breaking!")
        break
    print(i)  # Prints 1,2,3,4 then stops

print()

# Continue example - skip current iteration
for i in range(1, 6):
    if i == 3:
        print("Skipping 3")
        continue  # Skip the rest of this iteration
    print(f"Number: {i}")  # Prints 1,2,4,5 (skips 3)

a= int(input("შეიყვანე რიცხვი 1დან 10მდე: "))
import random
b = random.randint(1,10)
while a != b:
    print("არასწორია")
    a= int(input("შეიყვანე რიცხვი 1დან 10მდე: "))
if a==b:
    print(f"სწორია ეს რიცხვი იყო {a}")

b=[]
a = ["mwvadi", "qababi", "xinkali", "lobiani"]
for i in a:
    print(f"{a}, airchie romelime ")
    while True:
        print(f"{a}, airchie romelime an daasrulet q_ti")
        c = input("chaweret ")
        if c == "mwvadi":
            b.append(c)
        elif c == "qababi":
            b.append(c)
        elif c == "xinkali":
            b.append(c)
        elif c == "lobiani":
            b.append(c)
        elif c =="q":
            break
        else:
            print("gtxovt miutitot meniushi arsebuli kerdzebidan")
    break
print(f"tqven airchiet {b}")



print("Task 5 completed!")