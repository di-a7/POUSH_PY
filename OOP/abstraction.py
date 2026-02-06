# Abstraction: data hiding, hiding complex events or process from the user
# for example atm: 
#     user interface-> card insert, pin, balance 
#     complex_events -> card verifiy, pin verify, balance check, amount send

class Bike:
   clutch = False
   acc = False
   gear = False
   
   def start(self):
      clutch =True
      gear = True
      acc = True
      print("Bike start")


b1 = Bike()
b1.start()