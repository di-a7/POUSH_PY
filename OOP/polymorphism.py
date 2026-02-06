# Polymorphism: multiple forms, multiple class having same method name, depends on objects where the method is called
a = 10
b = 5

x = "Hello"
y = "Welcome"

print(a.__add__(b))
print(x.__add__(y))



class dog:
   def move(self):
      print("Legs")

class birds:
   def move(self):
      print("Wings")

class fish:
   def move(self):
      print("Fins")


d1 = dog()
b1 = birds()
f1 = fish()


d1.move()
b1.move()
f1.move()