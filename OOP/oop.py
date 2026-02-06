# OOP: Object Oriented Programming

# class: structures, blueprint
# object: real world entity (eg: pen, pencil, copy), a data created using class is called object

# syntax
# class class_name:
   # attibutes
   # methods

# create a class Student, with attributes, and method


class Student:
   name = None        # attributes: name, age
   age = None
   address = None
   
   def show_info(self):             # a function defined inside a class is termed method(show_info, get_info)
      print(f"""Name: {self.name}
Age: {self.age}
Address: {self.address}""")
   
   
   def get_info(self, name,age,address):
      self.name = name        # shyam.name = "Shyam"
      self.age = age          # shyam.age = "15"
      self.address = address  # shyam.address = "BTM"


ram = Student()      # objects are ram and shyam
print("RAM KO DATA")
ram.get_info("Ram","30","KTM")
# print(ram.name)
# print(ram.age)
# print(ram.address)
ram.show_info()

print("sHYAM KO DATA")
shyam = Student()
shyam.get_info("Shyam", "15", "BKT")
# print(shyam.name)
# print(shyam.age)
# print(shyam.address)
shyam.show_info()


# todo:
# create a Car class, define attributes brand, model, color and method show_detail, get_detail
# create 3 objects using the car class

# create a rectangle class with length and width attribute
# define methods: area(print out area of rectangle) and perimeter(print out perimeter of rectangle)
# create 3 objects using rectangle class

# create a book class with attribute title, author, pages
# define methods: get_info(), book_info(), is_thick():if page > 300 print a statement else print a statement