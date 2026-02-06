# integer: whole number
number = 18
print(type(number))

# float: decimal numbers
decimal = 15.2
print(type(decimal))

# sting: alphabets, characters
str = 'She\'s'
str = "She kjsdhfkshdf \"s\""    # Overriding
str = '''Hello                   # Overriding
This
"is" 
Python's
Class'''

print(str)
print(type(str))

# Group Datatypes
# list: [] is used to define list, stores multiple data, data of multiple datatype, mutable(changeable), ordered
my_list = ["this", "is", 1, 8, 55.5,("this", "is", 1, 8, 55.5)]
print(type(my_list))

# tuple: () used to define tuple, stores multiple data, data of multiple datatype, immutable(can not be change), ordered
my_tuple = ("this",'is', 58, 52.5,["this", "is", 1, 8, 55.5] )
print(type(my_tuple))

# set: {} used to define set, does not include duplicate data, unordered
my_set = {"a","b",10,50,"a","b"}
print(my_set)
print(type(my_set))

# dictionary: {} used to define dictionary, unordered, key:value pair, unique keys
my_dict = {1:"First", "a":"Hello",1:"second"}
print(my_dict)
print(type(my_dict))

# None type:
a = None
print(a)
print(type(a))

# Boolean datatype(true, false)
a = True
b = False

print(b)
print(type(b))

a = "hello"
b = "hii"

print("This", a, "and", b)
print("This " + a + " and " + b)

print(f"This {a} and {b}")



# todo
# define variable that contains your informations like name, age, ........
# print out your introduction