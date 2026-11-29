# inharitance is the cancept of oop where we can aquire properties and method og another class
# It helps us reuse existing code instead of writing it again.
# 2. Parent class and Child class
# - Parent class (Superclass): The class whose properties and methods are inherited.
# - Child class (Subclass): The class that inherits properties and methods from the parent.
class animal:
    def eat(self):
        print("animal can eat")
class dog(animal):
    def bark(self):
        print("barks")

d=dog()
d.eat()
d.bark()      

