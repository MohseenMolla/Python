
# # Range examples

for i in range(0, 10, 3):  
    print(i)

for i in range(2, 8):
    print(i)

for i in range(5):
    print(i)



# # Nested loops
for i in range(3):
    for j in range(3):
        print(f"({i}, {j})")



# # Looping through Lists
fruits = ['apple', 'banana', 'cherry']
for fruit in fruits:
    print(fruit)


# # Using enumerate
colors = ['red', 'green', 'blue']
for index, color in enumerate(colors):
    print(f"{index}: {color}")

for index, color in enumerate(colors, start=1):
    print(f"{index}: {color}")


# # Using zip

names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]

for name, age in zip(names, ages):
    print(f"{name} is {age} years old")


# # Looping through a string

for char in "hello":
    print(char)


# # Looping through a dictionary
person = {'name': 'John', 'age': 30}
for key, value in person.items():
    print(f"{key}: {value}")



# List comprehensions


squares = [x**2 for x in range(10)]


evens = [x for x in range(20) if x % 2 == 0]

# Nested comprehension
matrix = [[i*j for j in range(5)] for i in range(3)]

print(matrix)

count = 0
while count < 5:
    print(count)
    count += 1

while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input == 'quit':
        break



# Prime Number Checker (Basic)
num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if (num % i) == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")
else:
    print(num, "is not a prime number")


# Prime Number Checker (Optimized)

import math

num = int(input("Enter a number: "))

if num <= 1:
    print(num, "is not a prime number")
elif num == 2:
    print(num, "is a prime number")
elif num % 2 == 0:
    print(num, "is not a prime number")
else:
    # Only check odd numbers up to sqrt(num)
    for i in range(3, int(math.sqrt(num)) + 1, 2):
        if num % i == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")


# Number Guessing Game

import random

# Number Guessing Game
print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 100.")

# Randomly generate a number
number_to_guess = random.randint(1, 100)
guess = None
attempts = 0

# Loop until the user guesses correctly
while guess != number_to_guess:
    guess = int(input("Enter your guess: "))
    attempts += 1
    
    if guess < number_to_guess:
        print("Too low! Try again.")
    elif guess > number_to_guess:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number in {attempts} attempts.")