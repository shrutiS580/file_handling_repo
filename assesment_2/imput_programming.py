# Q1. Easy – Create an Employee class (4 marks)
# Create a class named Employee with a constructor to store:
# - Employee ID
# - Employee Name
# - Basic Salary
# Q6. Moderate – Datetime Module (4 marks)
# - Use the datetime module to store the employee joining date.
# - Display the joining date.
import datetime
from bonus import calculate_bonus 
import threading
import time
import asyncio
class employee:
    def __init__(self,emp_id,emp_name,emp_basicsalary,employee_joining_date):
        self.emp_id=emp_id
        self.emp_name=emp_name
        self.emp_basicsalary=emp_basicsalary
        self.__salary=emp_basicsalary
        self.employee_joining_date=employee_joining_date

# Q3. Moderate – Getter and Setter (4 marks)
# - Store salary as a private variable.
# - Create a getter method to return salary.
# - Create a setter method to update salary.

    def set_salary(self,salary):
        # Q5. Moderate – Exception Handling (4 marks)
# - If salary is less than or equal to zero, raise ValueError.
    
        if salary<=0:
            raise ValueError("enter valid salary digits")
        else:
            self.__salary=salary

    def get_salary(self):
        return self.__salary

# Q4. Moderate – Salary calculation (4 marks)
# Create a method calculate_bonus():
# - If salary is greater than ₹30,000, bonus = 10% of salary.
# - Otherwise, bonus = 5% of salary.


# Q7. Difficult – Module creation and import (4 marks)
# - Create a separate module named bonus.py.
# - Create a function calculate_bonus() inside it.
# - Import the function into your main program and use it to calculate bonus.
    def calculate_bonus(self):
        return calculate_bonus(self.__salary)

# Q9. Difficult – Multithreading (4 marks)
# - Create a method generate_report() that prints a report-generation message.
# - Use time.sleep(2).
# - Create a thread using threading.Thread().
# - Use start() and join().
    def generate_report(self):
        print("report is genrating")
        time.sleep(2)
        print("reprt is genreated")
            
# Q2. Easy – Create and display objects (4 marks)
# - Create two Employee objects.
# - Create a display() method to display employee details.
# - Call the method for both employees.        
    def display(self):
        print("employee id is = ",self.emp_id)
        print("employee name is = ",self.emp_name)
        print("employee basic salary is = ",self.get_salary())
        print("employee joining date is =" ,self.employee_joining_date)
        


# Q8. Difficult – Inheritance and Method Overriding (4 marks)
# - Create a class named Manager that inherits from Employee.
# - Override the calculate_bonus() method.
# - Managers receive a bonus of 20% if salary is greater than ₹30,000, otherwise 10%.

class manager(employee):
    def calculate_bonus(self):
        # return super().calculate_bonus()
        if self.get_salary() >30000:
            return self.get_salary()*0.20
        else:
            return self.get_salary()*0.10

employees=[]
managers=[]

# Q10. Difficult – Asyncio (4 marks)
# Create two asynchronous functions:
# - check_salary() – prints salary checking messages and uses asyncio.sleep(2).
# - send_salary_notification() – prints notification messages and uses asyncio.sleep(2).
# Run both functions using asyncio.gather() and asyncio.run().
async def check_salary():
    print("salary is checking")
    await asyncio.sleep(2)

async def send_salary_notification():
    print("salary cradited")
    await asyncio.sleep(2)  

async def main():
    await asyncio.gather(check_salary(),send_salary_notification())


emp_id=int(input("enter your emp_id"))
emp_name=input("enter your name")
emp_salary=int(input("enter salary"))
year = int(input("Enter joining year: "))
month = int(input("Enter joining month: "))
day = int(input("Enter joining day: "))
emp_joiningdate=datetime.date(year, month, day)

print("================================================================")
      
# e1=employee(101,"shreerudh",22000,datetime.date(2026,10,30))
e1=employee(emp_id,emp_name,emp_salary,emp_joiningdate)
employees.append(e1)


# e1.display()
new_salary = int(input("Enter updated salary: "))
try:
    e1.set_salary(new_salary)
except ValueError as e:
    print("salary digit error",e)

print("updated slary of employee is  = " ,e1.get_salary())
print("chk bonus",e1.calculate_bonus())
    
print("==========================================================")
e2=employee(102,"divya",30000,datetime.date(2020,4,26))
employees.append(e2)
# e2.display()
try:
    e2.set_salary(44000)
except ValueError as e:
    print("salary digit error",e)
print("updated slary of employee is  = " ,e2.get_salary())
print("chk bonus",e2.calculate_bonus())

print("============================================================")
print("Employee Details")

for emp in employees:
    emp.display()
    print("-------------------")

print("=======================manager===================================")
m1 = manager(103, "Rahul", 50000, datetime.date(2024, 5, 10))
managers.append(m1)
# m1.display()
print("manager salary is = " , m1.get_salary())
print("chk bonus",m1.calculate_bonus())
print("=======================manager===================================")

print("Manager Details")

for mgr in managers:
    mgr.display()
    print("-------------------")
print("======================================================================")

t=threading.Thread(target=e1.generate_report)
print("multithrading started")
t.start()
t.join()
print("main program end ")
print("======================================================================")
asyncio.run(main())


        