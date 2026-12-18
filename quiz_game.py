print("Welcome to my computer quiz! ")

playing = input("You want to play game ? Y/N " )

#one loop is Y != y here so we will use upper()
# which converts even y to Y  

if (playing.upper() !="Y"):
    # Used this build in method which helps in terminating the code instantly
    quit()

print("OK! Let's play :) ")

score = 0

answer = input("What does CPU stand for? ")
if (answer.lower() == "central processing unit"):
    print('Ureka .... Correct !')
    score += 1
else:
    print("Ooops You've got that wrong :( ")
    score -= 0.5 

answer = input("What does GPU stands for : ")
if (answer.lower() == "graphics processing unit"):
    print('Ureka .... Correct !')
    score += 1
else:
    print("Ooops You've got that wrong :( ")
    score -= 0.5 

answer = input("What does RAM stands for? ")
if (answer.lower() == "random access memory"):
    print('Ureka .... Correct !')
    score += 1
else:
    print("Ooops You've got that wrong :( ")
    score -= 0.5 

answer = input("What does PSU stands for  ")
if (answer.lower() == "power supply"):
    print('Ureka .... Correct !')
    score += 1
else:
    print("Ooops You've got that wrong :( ")
    score -= 0.5 

print("Congrats you've answered them all !! ")
print("Here is your score : ", score)