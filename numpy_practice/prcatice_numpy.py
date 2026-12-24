import numpy as np
# # arr=np.array([[20,40,50],[30,26,14]])
# # print(arr.shape)
# # print(arr.ndim)
# # print(arr.size)
# # print(arr.dtype)
# marks = np.array([20,30,40,18])
# print("mean of marks",np.mean(marks))
# print("medium",np.median(marks))
# print("sum",np.sum(marks))
# print("standerd deviation",np.std(marks))

# # NumPy allows us to perform operations on every element without writing loops.
# print(marks+5)
# print(marks*2)
# print(marks/10)
# print(marks**2)

# new_marks=np.reshape(marks,(2,2))
# print("new marks array",new_marks)
# sp=np.arange(0,6)
# print(sp)

# result=marks[marks>20]
# print(result)
# ----------------------------------------------------------------------------------

# 1. Create an array: [10, 25, 35, 45, 55, 65, 75].
# 2. Display numbers greater than 40.
# 3. Display numbers less than 50.
# 4. Display only even numbers.
# 5. Display numbers between 30 and 70.
arr=np.array([10,25,35,25,55,65,75])
result3=arr[arr>40]
print(result3)
result1=arr[arr<50]
print(result1)
even=arr[arr%2==0]
print(even)
result2 = arr[(arr > 30) & (arr < 70)]
print(result2)
result=np.where(arr>25)
print(result)

