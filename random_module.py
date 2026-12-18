# The random module in Python is a built-in module used to generate random numbers, select random elements, shuffle lists, and more.

'''
Function	Description
random()	    Generates a random float between 0 and 1 (excluding 1)
randint(a,b)	Generates a random integer between a and b (both included)
randrange(a,b)	Generates a random integer from a to b (excluding b)
uniform(a,b)	Generates a random floating-point number between a and b
choice()	    Selects one random element from a sequence
choices()	    Selects multiple elements, allowing repetition
sample()	    Selects multiple unique elements
shuffle()	    Shuffles a list
seed()	        Initializes the random number generator
'''

import random

number = random.randint(1, 10)

while True:
    guess = int(input("Guess a number between 1 and 10: "))

    if guess == number:
        print("Correct! You won!")
        break

    elif guess > number:
        print("Too high!")

    else:
        print("Too low!") 