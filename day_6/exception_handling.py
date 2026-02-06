# Exception Handling: 
# try: contains lines of code that might rise exceptions in the program
# except: contains block of code that is used to handle the exception rised from try block
# a try block can have multiple error specific except block but only one unspecified except block
# finally block is executed regardless of exceptions. 

try:
   a = int(input("Enter a number:"))
   print(a + 10)
   print(a / 0)
except NameError:
   print("Invalid input")
except ValueError:
   print("Value error. Entered data can not be converted to integer")
except:
   print("General except")
finally:
   print("THis is a finally block")


# implement exception handling and use function to wirte the program in questions from day5/if_else.py
