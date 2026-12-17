import numpy as np
# A scalar is a single value, such as 5 or 3.14. NumPy has its own scalar types too.
x = np.int64(25)
y = np.float64(3.14)
print(x)
print(type(x))
print(y)
print(type(y))
# Universal array functions (ufuncs)
# A universal function operates element by element on arrays.
#  Examples include np.add(), np.sqrt() and np.square()
a = np.array([20,30,40,50,60])
b = np.array([40,50,60,70,80])
print(np.sqrt(a))
print(np.square(a))
print(np.add(a,2))
print("print the addition of two array", np.add(a,b))
print("multiplication of two array",np.multiply(a,b))
print(np.mean(a))
print(np.median(b))

