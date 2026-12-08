import numpy as np
consumption=np.array([
    [2.4,3.2,2.1,1.4],
    [2.5,5.6,3.5,2.8],
    [3.6,3.9,3.7,5.8]
])
print(consumption)
# print avg consumption
print(np.mean(consumption))
# consumption veriation
print("consumption variation",np.std(consumption))
print("pean consumption",np.max(consumption))
print("peack consumption",np.argmax(consumption))