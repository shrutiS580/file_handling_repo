class Animal:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Animal name:", self.name)


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def show(self):
        self.display()
        print("Dog breed:", self.breed)


class Devyani(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def show2(self):
        self.display()
        print("Devyani breed:", self.breed)


d = Dog("Tommy", "Shih Tzu")
d1 = Devyani("Devyani", "Human")

d.show()
d1.show2()