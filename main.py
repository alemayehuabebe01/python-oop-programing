# from bankaccount import BankAccount
# from shopinglist import ShoppingList , Product
# from shape import Circle
# from abc import ABC, abstractmethod
import math


# c1 = Circle(20,"black",3,(2,4))


# print(c1.area)
# list1 = ShoppingList("mango")
# print(list1)
# list1.show()

# product1 = Product("tomato", 2)
# product2 = Product("muzi", 3)
# product3 = Product("Dinchi", 9)
# product4 = Product("Papayaa", 4)

# list1.add(product1)
# list1.add(product2)
# list1.add(product3)
# list1.add(product4)

# list1.add("Banana")
# print(list1)
# list1.show()




# acc1  = BankAccount(holder="Alemayehu Abebe", number=12345)
# print(acc1)
# print(type(acc1))

# print(acc1.balance)
# print(acc1.number)
# print(acc1.name)

# print(acc1.balance)
# acc1.deposit(20)
# print(acc1.balance)


# acc1.checkbalance()

# class A:
#     def __init__(self):
#          self.x = 10
        
# class B(A):
#     def __init__(self):
#         super().__init__()
#         self.w = 20


# class C(A):
#     def __init__(self):
#         super().__init__()
#         self.y = 40

# class D(B,C):
#     def __init__(self):
#         super().__init__()
    
# d1 = D()

# print(d1.x, d1.y,d1.w)
# class Shape:
#     def __init__(self, color):
#         self.color = color
    
#     @abstractmethod
#     def area(self):
#         # raise NotImplementedError(f"area method is not defined for {self.__class__.__name__}")
#         pass
#     def get_color(self):
#         return self.color
        
        
# class Circle(Shape):
#     def __init__(self, color, radius):
#         super().__init__(color)
#         self.radius = radius
#     def area(self):
#         return math.pi * self.radius **2
        

# class Rectangle(Shape):
#     def __init__(self, color, width,height):
#         super().__init__(color)
#         self.width  = width
#         self.height = height
#     def area(self):
#         return self.width * self.height
        

# c1 = Circle("Black", 3) 
# r1 = Rectangle(2,3,"blue")

# print(f"Area {c1.area()}")
# print(f"Area {r1.area()}")

class BankAccount:
    
    interest_rate = 1.5
    popultion = 0
    def __init__(self,number,holder,balance):
        self.number = number
        self.holder = holder
        self.balance = balance
        BankAccount.popultion += 1
        
    def calculate_interset_rate(self):
        interest = self.balance * BankAccount.interest_rate
        return interest
    
    
        
        
acc1 = BankAccount(123,"Alemayehu",20)
acc2 = BankAccount(123,"Tomas",23)


print(acc1.calculate_interset_rate())
print(acc2.calculate_interset_rate())
print(BankAccount.popultion)



        






        


 


        
        

