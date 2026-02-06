# todo:
# (dictioanry1)create a dictionary of username, password, username as key, password as value {"ram":"ram123"}
# (dictioanry2)create a dictionary with username as key, inital_balance as value {"ram":"500000"}
# ask user Login or Register
# if login:
   # ask the username, password from user
   # if the username exists in the list and the password is correct, show them 2 options:
      # 1. View Balance, 2. Add Balance
      # if user choice is 1. then show the detail
      # if the choice is 2 then get a amount to add from user and add it with the initial balance and print it out
   # if the username does not exist, print a statement
# if register:
   # get username, password, check if the username already exists. if exists get a new username from the user, if not and add it to the dictioanry1

# implement exceptions
# function based
# for loop
# while loop


userdetail = {"ram":"ram123", "shyam":"shyam123", "hari":"hari123"}
balance = {"ram":1000000, "shyam":5000, "hari":20000}


def view_balance(username):
   initial = balance[username]
   return initial

def add_balance(username):
   amount = int(input("Enter the amount you want to add: "))
   initial = balance[username]
   total = amount + initial
   return total

import json
def login(username,password):
   f = open('userdetail.txt','r')
   file = f.read()
   list_data = file.split('-')
   is_login = False
   for i in list_data:
      if i != '':
         dict_i = json.loads(i)              # json convert dictionary
         if username in dict_i and password == dict_i[username]:
            is_login=True
   
   if is_login:
      print("Login")
      opt = input("""1. View Balance
# 2. Add Balance >>""")
      if opt == '1':
         initial = view_balance(username)
         print(f"Your current balance is Rs.{initial}")
      elif opt == '2':
         total = add_balance(username)
         print(f"Your new balance is Rs.{total}")
   else:
      print("Invalid credentials")


def register(username, password):
   dict_data = {username:password}
   json_data = json.dumps(dict_data)      # dictionary lai convert to json
   f = open('userdetail.txt','a')
   f.write(f"{json_data}-")
   f.close()
   print("User registered")


# choice = input("Login or Register:").lower()
uname = input("Enter Username: ")
passw = input("Enter Password: ")
# if choice == "login":
login(uname,passw)
# elif choice == "register":
# register(uname,passw)

# if user choice is register get username, password and store it in a file(userdetail)
# if login, get user ko usernmae , password and check if the data exist using the file(userdetail)
# in case of add balance, get username, and balance to add and store it in a file(userbalance)
# in case of view balance, display the user balance form the file(userbalance)
