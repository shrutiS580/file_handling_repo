# Practice Question 1 – Constructor (4 Marks)
# Create a class Laptop that:
# 1. Uses a parameterized constructor to accept brand and price.
# 2. Stores both values using self.
# 3. Creates a display() method to print the laptop details.
# 4. Creates two objects with different brands and prices and displays their details
class laptop:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def display(self):
        print("laptop brand is",self.brand)
        print("laptop price is ",self.price)

l1=laptop("hp",75000)
l2=laptop("lenovo",80000)

l1.display() 
l2.display()   

        