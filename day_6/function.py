# # Function: def is used to define function, contains block of code, specific task

# # syntax
# # def function_name():
# #    block of code

# # Requirement:
# # print the introduction of user

# # parameters: variables defined at the time of function defination, they hold datas sent using arguments
# # arguments: variable/data that are sent dynamically to the parameters

# # Positional Argument: name = Ram, Age = 50
# def introduction(name,age):   # name and age are parameters
#    print(f"Name = {name}, Age = {age}")

# n = "Ram"
# a = 50

# introduction(50,"Ram")   # n and a are arguments
# introduction("SHyam",30)
# introduction("Sita",40)

# # keyword argument
# introduction(age = 50, name = "Ram")


# # Default Argument
# def introduction(name = "Default",age = 18):   # name and age are parameters
#    print(f"Name = {name}, Age = {age}")

# introduction(age = 50)   # n and a are arguments


# # todo:
# # get user details like name, address, age, DOB, contact,....
# # create a function that shows the details of the user
# # make a function calls with different datas


# def form(name, address,age,contact):
#    print(f"""\nName: {name}
# Address: {address}
# age: {age}
# contact: {contact}
#          """)

# n = input("Enter your name:")
# ad = input("Enter your address:")
# age = input("Enter your age:")
# c = input("Enter your contact: ")

# form(n,ad,age,c)
# form(contact = c, name = n, age = age, address=ad)

# # todo:
# # create a function based calculator
# # get two number from user
# # ask and get a operator(+,-,*,/) from user
# # if operator is +, add two numbers and give the output
# # if operator is -, subtract two numbers and give output
# # if operator is *, multiply two numbers and give output
# # if operator is /, divide two numbers and give output

# def add(a,b):
#    print(a + b)

# def sub(a,b):
#    print(a - b)

# def multiply(a,b):
#    print(a * b)

# def divide(a,b):
#    print(a / b)

# def cal():
#    n1 = int(input("Enter first number:"))
#    n2 = int(input("Enter second number:"))
#    op = input("Enter operator(+,-,*,/):")

#    if op == '+':
#       add(n1,n2)
#    elif op == '-':
#       sub(n1,n2)
#    elif op == '*':
#       multiply(n1,n2)
#    elif op == '/':
#       divide(n1,n2)

# cal()


# Global Variables can be used any where in the program, but incase of changing the value from inside the function global keyword as to be used
# local variables are defined inside the function and its scope is within that function only


# a = 10         # a, b are global variables
# b = 50
# print(a)
# def add():
#    global a
#    a += 10
#    print(a)


# add()
# print(a)


# return: by default it return None, returns the value in the line it was called, it ends the function
# multiple 3 with the value from add function
# def add (a, b):
#    c = a + b
#    print(c)
#    return c
#    print(c)

# d = add(10 , 50)
# print(d*3)



# requirements:
# add all the numbers given by user

# Args: takes multiple arguments and stores them in a tuple
# * to difine args
def add (*args):
   total = 0
   for i in args:
      total += i
   return total


d = add(10,50,60,80,5,10)
print(d)


# Kwargs: ** to define keyword arguments, takes multiple keyword arguments in dictioanry

def detail(**kwargs):
   for i,j in kwargs.items():
      print(f"{i} : {j}")
   print(kwargs.items())
   print(kwargs.keys())
   print(kwargs.values())

detail(name = "ram", age = 30, contact= "9852215332")
detail(name = "shyam", age = 10, contact= "95521", address = "KTm")
detail(name = "sita", age = 25)



