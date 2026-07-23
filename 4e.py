print("S113 Dhani Singh")
import numpy as np

arr = np.array([10, 50, 20, 80, 30, 80, 40])

max_value = np.max(arr)

filter_arr = arr[arr == max_value]

print("Original Array:", arr)
print("Maximum Value:", max_value)
print("Filtered Array:", filter_arr)
