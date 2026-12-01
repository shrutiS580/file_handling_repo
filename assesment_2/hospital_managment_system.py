# Q1. Patient Class – 4 Marks
# Create a class named Patient with a constructor to store:
# - Patient ID
# - Patient Name
# - Age
# - Disease

# Q6. Datetime Module – 4 Marks
# - Use the datetime module to store the patient admission date.
# - Display the admission date.

# Q9. Multithreading – 4 Marks
# - Create a method named generate_bill_report().
# - Use threading.Thread, start() and join().
# - Use time.sleep(2) inside the method.

import threading
import asyncio
import time
from bill import calculate_bill
import datetime
class Patient:
    def __init__(self,patient_id,patient_name,age,disease,amount,patient_admission_date):
        self.patient_id=patient_id
        self.patient_name = patient_name
        self.__age=age
        self.disease=disease
        self.amount=amount
        self.patient_admission_date=patient_admission_date

# Q3. Getter and Setter – 4 Marks
# - Make patient age a private variable.
# - Create getter and setter methods.
# - Do not accept age less than 1 or greater than 120.

    def get_age(self):
        return self.__age
    def set_age(self,age):
        if age<1 :
            raise ValueError("enter valid age")
        else:
            self.__age=age

# Q5. Exception Handling – 4 Marks
# - Raise ValueError if the bill amount is less than or equal to zero.
# - Handle the exception using try and except.

    def calculate_bill(self):
        if self.amount<=0:
            raise ValueError
            
        else:
            final_amount = calculate_bill(self.amount)
            print("bill accepted",final_amount)


# - Create a method named generate_bill_report().
# - Use threading.Thread, start() and join().
# - Use time.sleep(2) inside the method.

    def generate_bill_report(self):
        print("bill is genrating")
        time.sleep(2)


# Q2. Object Creation – 3 Marks
# - Create two patient objects.
# - Display their details.
    def display(self):
        print("Patient ID is =", self.patient_id)
        print("Patient name is =", self.patient_name)
        print("Patient age is =", self.__age)
        print("Patient disease is =", self.disease)
        print("bill amount is = ", self.amount)

# Q7. Inheritance – 4 Marks
# - Create a class named Doctor that inherits from Patient.
# - Override a method to display the doctor's assigned patient details.
class doctor(Patient):
    
    def display(self):
        print("Doctor assigned patient details:")
        super().display()


# Q8. Container – 4 Marks
# - Create two lists named patients and doctors.
# - Store objects in their respective lists.

patients=[]
doctors=[]

# Q10. Asyncio – 5 Marks
# Create two asynchronous functions:
# - check_patient_status()
# - send_notification()
# Run both using:
# - asyncio.gather()
# - asyncio.run()
async def check_patient_status():
   print("chaking patient status")
   await asyncio.sleep(2)


async def send_notification():
    print("send notification")
    await asyncio.sleep(2)


async def main():
    await asyncio.gather(check_patient_status(),send_notification())

print("========== Patient 1 ==========")

patient_id = int(input("Enter patient ID: "))
patient_name = input("Enter patient name: ")
age = int(input("Enter patient age: "))
disease = input("Enter patient disease: ")
amount=int(input("enter bill amount: "))
year=int(input("enter year"))
month=int(input("enter month"))
day=int(input("enter date"))
patient_admission_date=datetime.date(year,month,day)

print("=============================================================")
p1 = Patient(patient_id, patient_name, age, disease,amount,patient_admission_date)
# print("addimision date",p1.patient_admission_date)
new_age=int(input("enter your new age"))
p1.set_age(new_age)
print("updated age is = ",p1.get_age())


print("=============================================================")

p1.display()
print("addimision date",p1.patient_admission_date)
try:
    p1.calculate_bill()
except ValueError as e:
    print("invalid amount",e)

print("=============================================================")

print("========== Doctor Assigned Patient ==========")

d = doctor(patient_id, patient_name, age, disease,
           amount, patient_admission_date)
d.display()

print("==================using container++++=============================")
# - Display all records using loops.
patients.append(p1)
for pat in patients:
    pat.display()
print("=============================================================")

doctors.append(d)    
for mg in doctors:
    mg.display()
t=threading.Thread(target=p1.generate_bill_report)
t.start()

print("=============================================================")

t.join
print("bill genrated")
print("===============asyncio run===============================")
asyncio.run(main())

# print("========== Patient 2 ==========")

# patient_id = int(input("Enter patient ID: "))
# patient_name = input("Enter patient name: ")
# age = int(input("Enter patient age: "))
# disease = input("Enter patient disease: ")
# print("=============================================================")

# p2 = Patient(patient_id, patient_name, age, disease)
# p2.display()
