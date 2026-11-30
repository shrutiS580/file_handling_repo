# a classmethod is method  that work with the class itself rather than particular object
# We use the @classmethod decorator to create a class method.
class Student:
    college = "ABC College"

    @classmethod
    def change_college(cls, new_name):
        cls.college = new_name

    def display(self):
        print("College:", self.college)


s1 = Student()

s1.display()

Student.change_college("XYZ College")

s1.display()