# Slicing is one of the most important NumPy 
# concepts because it allows us to extract specific elements from an array.
# Slicing means extracting a portion of an array.
import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])

print(arr)
# Suppose we want only 20, 30, 40.
# syntax
# array[start:stop:step]
# start = Starting index
# stop= Ending index (excluded)
# step= How many positions to jump
print(arr[1:4])
print(arr[:3])
print(arr[2:])
print(arr[:])
# 4. Slicing using step
# Step tells NumPy how many positions to jump.
arr = np.array([10, 20, 30, 40, 50, 60])
print(arr[::2])
print(arr[1::2])
# 5. Negative indexing
# Negative indexing means accessing elements from the end of the array.
arr = np.array([10, 20, 30, 40, 50, 60])

print(arr[-1])
print(arr[-2])
print(arr[-3])
print(arr[-3:])
# The step is -1, so NumPy moves backwards through the array.
print("reverse arrya",arr[::-1])