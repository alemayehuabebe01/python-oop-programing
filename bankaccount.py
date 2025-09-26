from os import name

class BankAccount:
     def __init__(self, holder, number , balance=0):
          print("A new bank account was is created")
          self.number = number
          self.balance = balance
          self.name = holder
          
     def deposit(self, amount):
         self.balance += amount
    
     def withdraw(self, amount):
          if amount <=  self.balance:
              self.balance -= amount
          else:
              print("not enough money")
     def __str__(self):
         return f"Bank Account {self.number}, {self.name}, {self.balance}"
     
     def checkbalance(self):
         available_balance = self.balance
         print(f"Your Curent Balance Is: {self.balance}")
         
         
          

