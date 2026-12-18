import random 

# This generates a random integer between a and b (excluding b)
# r =random.randrange(-5,11)
# print(r) 

number = input("Type a number : ")

if number.isdigit():
    number = int(number)

    if(number <= 0):
        print("Please type a number larger than 0 :( ")
        quit()
else:
    print("Enter a number next time :) ")
    quit()

random_number = random.randint(0,number) 
guesses = 0

while True:
    guesses += 1
    user_guess = input("Make a guess: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print('Pls type a number next time :~) ')
        continue # we have written continue which will start the loop again coz guessed no is not an integer 
    if( user_guess == random_number):
        print("Ureka you found the write number :)) ")  
        break
    else:
        # print("You got it wrong")
        if user_guess > random_number:
            print("Too HIGH ^ ")
        elif user_guess < random_number:
            print("Tpp LOW ")
        
    
print("You guessed in " + str(guesses) + " no of gusses")