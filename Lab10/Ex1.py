# Analyze an array of percentile and income tuples using NumPy

import numpy as np

# Each tuple contains (percentile, household income).
hh_income = [  
		(10, 14629),
		(20, 25600),
		(30, 37002),
		(40, 50000),
		(50, 63179),
		(60, 79542),
		(70, 100162),
		(80, 130000),
		(90, 184292),
	]


hh_income_array = np.array(hh_income)

#report the dimensions of the array and the number 
print(f"dimensions od the array: {hh_income_array.shape}")
print(f"Number of elements in the array: {hh_income_array.size}")

for i in range(hh_income_array.shape[0]):
    percentile, income = hh_income_array[i]
    print(f"Percentile: {percentile}, Income: {income}")

for i in range(hh_income_array.shape[0]):
    print(hh_income_array[i, 0], hh_income_array[i, 1])