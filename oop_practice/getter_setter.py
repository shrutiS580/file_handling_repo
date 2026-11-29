
# encapsulation is the process where wrapping the data (variable) , and method together inside a class
# class bankaccount:
#     def __init__(self):
#         self.__balance=5000

#     def set_balance(self,balance):
#         self.__balance=balance    
#     def get_balance(self):
#         return self.__balance

# b=bankaccount()
# print("intial bank balance is",b.get_balance())
# b.set_balance(6000)
# print("updated balance is",b.get_balance())    


# 1. Create a private variable __balance.
# 2. Create a setter method set_balance() to update the balance.
# 3. Create a getter method get_balance() to access the balance.
# 4. Create an object and display the balance using the getter.
class bank_account:
    def __init__(self):
        self.__balance=5000
    def  set_balance(self,balance):
        if balance >0:
            self.__balance=balance
        else:
            print("invalid balance amount")    
    def get_balance(self):
        return self.__balance

b=bank_account()
print("intial bank balance of your bank is ",b.get_balance())
b.set_balance(60000)
print("your updated balance is",b.get_balance())          