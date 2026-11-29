# Q2. Employee Class

# Create a class named Employee with:
# 1. Constructor accepting employee name and salary.
# 2. Store both values using self.
# 3. Create a method display() to print employee details.
# 4. Create two objects with different employee details and call their display methods.
class employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def display(self):
        print(self.name)
        print(self.salary)

el=employee("\nshruti",22000)
e2=employee("\ndevyani",35000)
el.display()
e2.display()         