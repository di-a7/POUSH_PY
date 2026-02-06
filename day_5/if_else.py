# if else statement in Python
# conditional statements(Boolean data), condition True-> statement inside the block are executed, condition False-> statement inside the block are not executed
# Boolean Value dependent

# if keyword starts if else statment, if is must
# multiple elif can be defined for a if else statement, elif takes conditions
# statements inside else block is automaticaly executed if all the given contitions are fales, else does not take condition

# Syntax:
# if condition:
#    statement1
#    statement2
# elif condition:
#    statement1 
#    statement2 
# elif condition:
#    statement1 
#    statement2 
# else:
#   statement1
#   statement2


# a = 50
# b = 5

# if a < b:
#    print('A is less than B')
# elif a == b:
#    print("A and B are equal.")
# elif a > b:
#    print("B is less than A")
# else:
#    print('Else block') 


# todo:
# get a two numbers(x,y) from a user
# if x is greater than y, print {x} is greater than {Y}
# if y is greater than x, print {y} is greater than {x}
# if x and y are equal, print {x} and {y} are equal

# Simple Calculator
# get two number from user
# ask and get a operator(+,-,*,/) from user
# if operator is +, add two numbers and give the output
# if operator is -, subtract two numbers and give output
# if operator is *, multiply two numbers and give output
# if operator is /, divide two numbers and give output

# Mark Evaluator
# get the total exam marks from user (the marks should be greater than 0 and less than 100)
# if the marks is greater than or equal 90 and less than or equal 100, print a statement like Excellent
# if the marks is greater than or equal 80 and less than 90, print a statement 
# if the marks is greater than or equal 70 and less than 80, print a statement 
# if the marks is greater than or equal 60 and less than 70, print a statement 
# if the marks is greater than or equal 50 and less than 60, print a statement 
# if the marks is greater than or equal 40 and less than 50, print a statement 
# if the marks is less than 40, print a statement 
# if the input marks is less than 0 or greater than 100 , print a statement

# create a list of username
# ask the name of the user
# if the username exist in the list of username, print User Exists
# if the username does not exist in the list of username, print User doesnot exists

# Sessior, Paper, Rock
# get a input from user1(s,p,r)
# get a input from user2(s,p,r)
# if input of user1 and user2 are equal, print a statement 'Tie'
# if user1 -> s, user2 -> p: print User1 wins
# if user1 -> s, user2 -> r: print User2 wins
# if user1 -> p, user2 -> s: print User2 wins
# if user1 -> p, user2 -> r: print User1 wins
# if user1 -> r, user2 -> s: print User1 wins
# if user1 -> r, user2 -> p: print User2 wins


# nested if-else
# a = 50
# b = 5
# c = 1

# if a < b:
#    print('A is less than B')
#    if a < c:
#       print("A is the smallest.")
#    elif a == c:
#       print("A and C are equal.")
#    else:
#       print("A is greater than C.")
# elif a == b:
#    print("A and B are equal.")
#    if a < c:
#       print("A is the smallest.")
#    elif a == c:
#       print("A and C are equal.")
#    else:
#       print("A is greater than C.")
# elif a > b:
#    print("B is less than A")
#    if a < c:
#       print("A is the smallest.")
#    elif a == c:
#       print("A and C are equal.")
#    else:
#       print("A is greater than C.")
# else:
#    print('Else block')
#    if a < c:
#       print("A is the smallest.")
#    elif a == c:
#       print("A and C are equal.")
#    else:
#       print("A is greater than C.")

# Requierment:
# if age is less than 18, print The user is cant vote
# if age is greater than or eqal to 18, 
#     print the user can vote, 
#     ask if the user has voter card or not, 
#        if yes, print a statment, 
#        if not then print a statment
age = 20

if age < 18:
   print("The user can not vote.")
elif age >= 18:
   print("The user can vote.")
   yn = input("Do you have a voter card?(y/n)")
   if yn == 'y':
      print("Very GOod.")
   elif yn == 'n':
      print("Get a voter card.")


# todo:
# get user age
# if the age is greater or equal to 16, print("You are eligible for Licence.")
   # ask if the user has license or not. if yes print a statement, if no print a statement
# if the age is less than 16, print("You are not eligible for licence.")
   # ask if they will be applying for licence. if yes print a statement, if no print a statement