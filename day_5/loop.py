# Loop: 

# While loop: conditional (boolean data), if the condition is True then the statements inside the while block is executed
# after every loop the condition is checked again

# while condition:
#    statement1
#    statement2
#    statement3

# a = 0
# b = 3

# while a < b:
#    print("A is less than B")
#    a += 1      # 3

# print("While Loop ends.")

# break: end the loop and read the new line
# a = 0
# b = 3

# while a < b:
#    print("A is less than B")
#    a += 1      # 2
#    if a == 2:
#       break

# print("While Loop ends.")



# continue: current loop end, start a new loop
a = 0
b = 3

while a < b:
   a += 1 
   if a == 2:
      continue
   print(f"A is less than B {a}")

print("While Loop ends.")

# todo:
# implement  loop in simple calculator
# implement  loop in Mark Evaluator
# implement  loop in Sessior, Paper, Rock

