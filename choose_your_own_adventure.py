name = input("Type your name : ")
print("Welcome ", name, "to the game !!")

answer = input("Youre on a dirt road, it has come to an end and you can go left or right. Which way would you like to go? ").lower()

if answer == "left":
    answer = input("You come to a river, you can walk around it or swim accross? Type walk to walk around and swim to swim across: ").lower()

    if answer == "swim":
        print("You swim accross and were eaten by an alligator ")
    elif answer == "walk":
        print("You walked for many miles, ran out of water and you lost the game ")
    else: 
        print("Not a valid answer ")

elif answer == "right":
    answer = input("You came to a brigde, it looks wobly, do you want to cross it or head back (cross/back)?  ").lower()

    if answer == "back":
        print("You go back and lose :( ")
    elif answer == "cross":
        answer = input("You cross the brigde and meet the stranger. Do you want to talk to them or not? (Y/N) ").lower()

        if answer == "y":
            print("You talked to the strange and they give you the gold YOU WIN !!")

        elif answer == "n":
            print("You ignore the stranger and they are offended You LOSE!! ")

        else:
            print("Not a valid option :@ ")
    else: 
        print("Not a valid answer ")
    
else: 
    print('Not a valid option. You lose. ')

print("ThankYou for Playing BA! BA!")