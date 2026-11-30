# Create a Student class with a constructor to store the following student details:
# - RollNo
# - Name
from grade import calculate_grade
import datetime
import threading
import time

class student:
    def __init__(self,name,roll_no,addmitiondate,marks):
        self.roll_no=roll_no
        self.name=name
        self.__marks = 0
        self.set__marks(marks)
        self.addmitiondate=addmitiondate
# Implement getter and setter methods for student marks.
# Question: Handle invalid marks using Exception Handling.
# Modify your Student class to:
# 1. Accept student marks.
# 2. Check whether marks are between 0 and 100.
# 3. If marks are less than 0 or greater than 100, raise a ValueError.
# 4. Use try and except to handle the error.
# 5. Display a suitable error message.
    def set__marks(self,marks):
        if marks<0 or marks>100:
            raise ValueError("enter marks between 0 to 100")
        self.__marks=marks


    def get__marks(self):
        return self.__marks    

# Implement a method calculate_grade() inside the Student class using these conditions:
    def calculate_grade(self):
            return calculate_grade(self.__marks)
    #     self.grade=self.get_marks()
    #     if self.get_marks()>=90:
    #         return "a"
    #     elif self.get_marks() >=75 :
    #         return "b"
    #     elif self.get_marks() >= 50 :
    #         return "c"
    #     elif self.get_marks()<50:
    #         return "f"
    #     else:
    #         raise ValueError ("enter a valid marks")

# Difficult (5 Marks): Create and Import a Module
# Question: Create a separate Python module named grade.py that contains a function to calculate student grades.
# Import that module into your main Student program and use its function to calculate the grade.
# inharitance ovveride 
    def report(self):
        print("report genration started")
        time.sleep(4)
        print("report genrated")


    
        
            
# Create object and display details (5 marks)
# Now, using the Student class, create an object and display the student details.
    def display(self):
        print("student name is",self.name)
        print("student roll no is",self.roll_no)
        print("student addmition date",self.addmitiondate)
        # print("grade is",self.calculate_grade())
        print("marks",self.get__marks())


class meritstudent(student):
    def calculate_grade(self):
        if self.get__marks()>=90:
            return "a+"
        else:
         return super().calculate_grade()

    
print("============================================")

m=meritstudent("rushi",180,datetime.date(2026,8,11),95)
       
print("grade",m.calculate_grade())
m.display()
print("============================================")

s1=student("shruti",189,datetime.date(2025,8,11),30)
try:
    s1.set__marks(10)
except ValueError as e:
    print("error",e)    
t1=threading.Thread(target=s1.report)
t1.start()
# Question: Use the datetime module to store the student's admission date.
# Store admission date in Student class
s2=student("devyani",164,datetime.date(1014,12,10),80)
s3=student("swetha",110,datetime.date(2000,9,30),60)
s3.set__marks(90)

s2.set__marks(94)
s1.display()
print("marks for student is ",s1.get__marks())
print("grade is",s1.calculate_grade())

print("==============================================")
s2.display()
print("marks for student is ",s2.get__marks())
print("grade",s2.calculate_grade())
print("==============================================")

s3.display()
print("marks for student is ",s3.get__marks())
print("grade",s3.calculate_grade())
print("==============================================")

t1.join()        
print("main proggram complete")







        