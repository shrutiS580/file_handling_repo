import numpy as np
marks = ([20,30,40,50,60,70])
print(marks)
print(marks*2)
a=np.array([
    [[10,20],[30,40]],
    [[20,40],[50,70]]
    ])
print(a)
print("Number of rows and columns",a.shape)
print("	Number of dimensions",a.ndim)
print("	Total number of elements",a.size)
print("	Data type of eements",a.dtype)
print(marks[0])
print(marks[3])
b = np.array([[10, 20, 30],
              [40, 50, 60]])

print(b[0, 1])  # 20
print(b[1, 2])  # 60