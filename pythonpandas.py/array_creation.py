import numpy as np
# 1. np.zeros()
# Creates an array filled with zeros.
a=np.zeros(shape=5)
print(a)
b=np.zeros((2,3))
print(b)
# 2. np.ones()
# Creates an array filled with ones.
c=np.ones(shape=5)
print(c)
d=np.ones((2,6))
print(d)
# 3. np.arange()
# Creates an array containing a sequence of numbers.
e=np.arange(1,10,2)#one se start karo 10 pa ruko 2 ka gap lo
print(e)
f=np.arange(5)
print(f)
# 4. np.linspace()
# Creates equally spaced numbers between two given values.
g=np.linspace(1,10,5)
print(g)
# 5. np.full()
# Creates an array filled with a specified value.
h=np.full(5,7)
print(h)
i=np.full((2,3),9)
print(i)