# Encapsulation: data hiding, data private to prevent direct access of attributes and method using object
# normal method should be used to call private attributes and methods

class Login:
   __email = None
   __password = None
   
   def get_detail(self, email, password):
      self.__email = email
      self.__password = password
   
   def __show_detail(self):
      print("This is show detail method")
      print(f"""Email: {self.__email}
Password: {self.__password}""")
   
   def show(self):
      print("This is show method")
      return self.__show_detail()


person1 = Login()
person1.get_detail("person1@example.com", "Person123")
person1.show()



# Todo:
# create a class Bank with attribute back_account, balance, method to get_info, show_detail
# the account, balance, show_detail, get_info should not be directly accessable
# print out the bank detail

# git download, github account create