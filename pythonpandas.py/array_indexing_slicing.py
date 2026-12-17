# indexing means a accesing a particular element of array
import numpy as np
a=np.array([10,20,30,40])
print(a[0])
print(a[1])
print(a[-1])
print(a[-2])
# Slicing means extracting a range of elements from an array.
b=np.array([1,2,3,5,6,7,8,9])
print(b[1:4])
print(b[0:7])
print(b[:3])
print(b[2:])
print([b[::2]])
print(b[::-1])
c=np.array([[1,2,3],
            [4,5,6],
            [7,8,9]])
print(c[0,0])
print(c[0,2])
print(c[1,2])
print(c[2,1])
