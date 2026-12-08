# NumPy (Numerical Python) is a Python library used for numerical calculations and working with arrays.
# NumPy makes mathematical operations on collections of numbers easier and faster.
import numpy as np
# 2. NumPy Arrays (ndarray)
# An array is a collection of elements of the same data type, generally stored in a structured format.
num=np.array([10,20,30,40])
print(num)
# Here:
# np is the NumPy alias.
# array() creates a NumPy array.
# num stores the array.
print(num*2)
print(num.ndim)
# ndim tells us the number of dimensions.
b = np.array([
    [10, 20, 30],
    [40, 50, 60],
    # [34, 44, 56]
])

print(b)
print(b.ndim)
# two dimentnal arrya
c = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])
print(c)
print(c.ndim)
# three dimentnal arrya

arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
print(arr)
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)