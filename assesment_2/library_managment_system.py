import datetime
from fine import calculate_fine
import threading
import time
import asyncio
# Q1. Easy – Create a Book class (4 marks)
# Create a class named Book with a constructor to store:
# - Book ID
# - Book Name
# - Student Name
# Q6. Moderate – Datetime Module (4 marks)
# Use the datetime module to store the book issue date. 

class book:
    def __init__(self,book_id,book_name,student_name,book_days,dateof_issued):
        self.book_id=book_id
        self.book_name=book_name
        self.student_name=student_name
        self.__book_days=book_days
        self.dateof_issued=dateof_issued

# Q3. Moderate – Getter and Setter (4 marks)
# Implement getter and setter methods for the number of days a book is issued.
# Q5. Moderate – Exception Handling (4 marks)
# Handle invalid issued days. If the number of days is less than or equal to zero,
# raise a ValueError and handle it using try and except.
    def set_no_of_days(self,book_days):
        if book_days<=0:
            raise ValueError("plz enter valid days")
        else:
          
          self.__book_days=book_days

    def get_no_of_days(self):
        return self.__book_days  

# Q4. Moderate – Calculate Fine (4 marks)
# Create a method calculate_fine():
# - If issued days are 7 or less, fine is ₹0.
# - If issued days are more than 7, charge ₹5 per extra day.

# Q7. Difficult – Create and Import a Module (4 marks)
# Create a separate module named fine.py containing a function to calculate the fine.
# Import and use that function in your Book class.
    def calculate_fine(self):
        return calculate_fine(self.__book_days)
# Q2. Easy – Create objects (4 marks)
# Create two Book objects with different details and display their information using a display() method.
   

# Q9. Difficult – Multithreading (4 marks)
# Create a thread to generate a book issue report. Use sleep() and join(). 
    def book_report(self):
        print("report is started ")
        time.sleep(2)
        print("report id genrated")
        

    def display(self):
        print("book id is = ",self.book_id)
        print("book name is = ",self.book_name)
        print("student name is = ",self.student_name)
        print("student book given days",self.get_no_of_days())
        print("Book Issue Date:",self.dateof_issued)

# Q8. Difficult – Inheritance and Method Overriding (4 marks)
# Create a child class named PremiumBook that inherits from Book.
# - Override calculate_fine().
# - Premium members pay ₹2 per extra day instead of ₹5.
class premiumbook(book):
    # class premiumbook(book):
    def calculate_fine(self):
        if self.get_no_of_days() > 7:
            extra_days = self.get_no_of_days() - 7
            fine = extra_days * 2
            return fine
        else:
            return 0

# Q10. Difficult – Asyncio (4 marks)
# Create two asynchronous functions:
# - check_book() – displays a message that the book is being checked.
# - send_notification() – displays a message that the student is being notified.
# Use asyncio.gather() to execute both functions together.

async def check_book():
        print("**the book is being checkeing.**")
        await asyncio.sleep(2)
        print("the book is being checked.")

async def send_notification():
        print("**sending_notification**")
        await asyncio.sleep(2)
        print("send_notification")

async def main():
       await asyncio.gather(check_book(),send_notification()) 
       
b1=book(301,"it resarch","shatru",5,datetime.date(2006,11,15))  


b2=book(302,"kaavi","richa",6,datetime.date.today())
b1.display()   
try:

    b1.set_no_of_days(10)
except ValueError as e:
    print("error find",e)


# print("days of geetting book",b1.get_no_of_days())
print("chek fine",b1.calculate_fine())



print("=============================================")
b2.display()  
try:
    b2.set_no_of_days(11)
except ValueError as e:
    print("find eroor",e)    

# print("days of geeting book",b2.get_no_of_days())  
print("chek fine",b2.calculate_fine())

print("=============================================")
b3 = premiumbook(303, "Python", "Rahul", 10, datetime.date.today())

b3.display()

print("Premium Fine:", b3.calculate_fine())
print("=================================================================")

t1=threading.Thread(target=b1.book_report)
print("multithreding started")
t1.start()
t1.join()
print("main proggrame end")
print("===============================================================")
asyncio.run(main())
print("===============================================================")
