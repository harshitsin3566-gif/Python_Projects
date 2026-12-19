"""_______Encypting the Password______"""

from cryptography.fernet import Fernet
from pathlib import Path

KEY_FILE = Path(__file__).resolve().parent / "key.key"
# master_pwd = input("What is the master password ? ")

"""def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)"""


def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key

master_pwd = input("What is the master password? ")
key = load_key() #+ master_pwd.encode()
fer = Fernet(key)

def view():
    with open('Passwords.txt', 'r') as f:
        for line in f.readlines():
            data = (line)
            user, passw = data.split("|")
            print("User : ", user,",", "Password : ",fer.decrypt(passw.encode()).decode())

def add():
    name = input('Account name: ')
    pwd = input("Password: ")

    # Using with is :main advantage is that you don't need to manually close a file after using it
    # The first one is file name and the other one is the mode we have three modes alog with (a,w,r)
    with open('Passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")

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