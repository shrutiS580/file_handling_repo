# colum:patient 1,2,3
# row:threee illustractive timing reading of heart rate
import numpy as np
heart_rate = np.array([
    [72,80,85],
    [76,72,84],
    [82,85,90],
])
print(heart_rate)
# avg heart rate of each patient
print(heart_rate.mean(axis=0))
# heighest hear rate of each patient
print(heart_rate.max(axis=0))
# reading above threshold 80
print(heart_rate>80)