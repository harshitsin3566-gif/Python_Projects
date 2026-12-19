'''
The password Manager Project  is a beginner-to-intermediate Python tutorial where you build a tool to store account usernames and encrypted passwords in a text file
'''
'''
Else is we didn't use the with we must update the file and manually close it like this 
file = open("data.txt", "w")

file.write("Hello Python")

file.close()

Using with is 
with open("data.txt", "w") as file:
    file.write("Hello Python")

'''
'''
w mode is it writes over the file and if file is already existing it overwrites it 
r mode is to only read the file 
a is apend mode this ends something to the end of the file (and creates a new file if it dosen't exist)

'''

master_pwd = input("What is the master password ? ")

def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            data = (line)
            user, passw = data.split("|")
            print("User : ", user,",", "Password : ",passw)

def add():
    name = input('Account name: ')
    pwd = input("Password: ")

    # Using with is :main advantage is that you don't need to manually close a file after using it
    # The first one is file name and the other one is the mode we have three modes alog with (a,w,r)
    with open('passwords.txt', 'a') as f:
        f.write(name + "|" + pwd + "\n")

while True:
    mode = input ("Would you like to add a new password or view existing ones? (view/add) OR press Q to quit  ").lower()

    if mode == "q":
        break
    if mode == "view":
        view()
    elif mode == "add":
        add()
    else: 
        print("Invalid mode. ")
        continue