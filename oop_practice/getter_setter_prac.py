# Practice Question 1 – Easy to Moderate (4 Marks)
# Create a class Student that:
# 1. Stores a private variable __marks using a constructor.
# 2. Has a setter method set_marks() to update marks.
# 3. Has a getter method get_marks() to return marks.
# 4. Creates an object, updates the marks to 90, and displays the updated marks.
# class student:
#     def __init__(self):
#         self.__marks=90

#     def set_marks(self,marks):
#         self.__marks=marks
#     def get_marks(self) :
#         return self.__marks
# s=student()
# print("student marks is ",s.get_marks())
# s.set_marks(90.5)
# print("updated student mark is ",s.get_marks())
# ==============================================================================================
# Next: Practice Question 2 (4 Marks)
# Create a class Employee that:
# 1. Stores private variables __name and __salary.
# 2. Uses a constructor to initialize both variables.
# 3. Creates getter methods for both variables.
# 4. Creates a setter method to update salary.
# 5. Creates an object and displays the employee details before and after updating salary.
class employee:
    def __init__(self):
        self.__name ="shruti" 
        self.__salary=70000
    # def set_employee_name(self,name):
    #     self.__name=name  
        
    def set_employee_salary(self,salary):
        self.__salary=salary
    def get_employee_name(self):
        return self.__name
    def get_employee_salary(self):
        return self.__salary

em=employee()
print("employee name ",em.get_employee_name())    
print("employee salary",em.get_employee_salary())

# em.set_employee_name("devyani")
# print("updated name of employee is ",em.get_employee_name())
# print("employee salary",em.get_employee_salary())
em.set_employee_salary(5000)
print("updated salary of employee is ",em.get_employee_salary())

       