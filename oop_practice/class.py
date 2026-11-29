# Question 1: Student Class

# Create a class named Student with:
# 1. Student name.
# 2. Roll number.
# 3. A method named display() to print student details.
# 4. Create an object and call the display method.

class student:
    def __init__(self):
        self.name ="shruti"
        self.roll=189
    def display(self):
        print("name is ",self.name)
        print("roll no is ", self.roll)

st=student()
print(st.name)
print(st.roll)
st.display()            