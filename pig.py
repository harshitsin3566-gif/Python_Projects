''''
What this game do is 
Multiplayer game you have a dice you add up the number you got into your score and let say a target is 50 who ever hits 50 wins the game first 
The pitch is that if you hit 1 while rolling you have no further chance of rolling that's gonna be your score 
actually youre score becomes zero when its one 
'''

import random

# dice = random.randint(1,6)

def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)

    return roll

while True:
    players = input("Enter the number of players (2/4) ")

    if players.isdigit():
        players = int(players)
        if 2<= players <= 4:
            break
        else:
            print("Must be between 2 and 4 ")
    else:
        print("Invlaid :@ ")

max_score = 10

'''
This type of loop in Python is called List Comprehension.
    - 0 means what value to insert into the list.
    - for starts the loop.
    - _ is a variable name traditionally used when we don't need the loop variable.
    - range(players) determines how many times the loop runs.
Important: _ is not a special Python keyword. It is simply a naming convention.
'''

players_scores = [0 for _ in range(players)]

while max(players_scores)<max_score:

    for player_idx in range(players):
        print("\nPlayer", player_idx + 1, "has started\n")
        current_score = 0
        print("Your total scores is : ", players_scores[player_idx], "\n")

        while True:
            shoud_roll = input("Would you like to roll? (Y/N)").lower()
            if(shoud_roll != "y"):
                break

            value = roll()
            if value == 1:
                print("You rolled  1! Turn Done :# ")
                current_score = 0
                break
            else:
                current_score += value 
                print("You rolled a : ", value)
            print("Your Score is ", current_score)
        players_scores[player_idx] += current_score
        print("Your total score is : ", players_scores[player_idx])

max_scores = max(players_scores)
winning_idx = players_scores.index(max_scores)
print("Player number", winning_idx + 1, "is the winner of the game with a score of : ", max_scores )