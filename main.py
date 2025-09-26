# from bankaccount import BankAccount
# from shopinglist import ShoppingList , Product
# from shape import Circle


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

class A:
    def __init__(self):
         self.x = 10
        
class B(A):
    def __init__(self):
        super().__init__()
        self.w = 20


class C(A):
    def __init__(self):
        super().__init__()
        self.y = 40

class D(B,C):
    def __init__(self):
        super().__init__()
    
d1 = D()

print(d1.x, d1.y,d1.w)


 


        
        

