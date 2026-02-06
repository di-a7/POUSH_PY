# Pillars of Object Oriented Programming
# - Inheritance
# - Polymorphism
# - Encapsulation
# - Abstraction


# Inheritance:  
# Child class can use the properties from parent class
# can define new attributes and properties in chield class
# methods from parent class can be override (parent class ko method and child class ko method name must be same)
# properties of parent class can be used by child class but child class ko properties can not be used by parent class

class Car:           # Car Parent class
   brand = None
   model = None
   color = None

   def get_detail(self, brand, model, color):
      self.brand = brand
      self.model = model
      self.color = color

   def show_detail(self):
      print(f"Brand: {self.brand}, Model: {self.model}, Color: {self.color}")


class EV(Car):    # EV child class
   speed = None
   
   def get_speed(self, speed):
      self.speed = speed
   
   def show_detail(self):
      print(f"Brand: {self.brand}, Model: {self.model}, Color: {self.color}, Speed: {self.speed}")



ev1 = EV()
ev1.get_detail("EV_brand", "EV_model", "EV_color")
ev1.get_speed("120pr hr")
ev1.show_detail()


# todo:
# create Animal class with attributes eye, legs, ears,..... and methods sound, move
# create dog class that inherits the animal class define a unique attibute and method in dog class and override a method from parent class
# create fish class that inherits animal class define a unique attribute and method in fish class and override a method from parent class
# create an object of each class 