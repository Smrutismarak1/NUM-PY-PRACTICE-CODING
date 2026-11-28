# BOLEAN INDEXING
# bolean indexing

import numpy as np
arr = np.array([10, 20, 30, 40, 50])

print(arr[arr > 30])
#  for checking

marks = np.array([45, 78, 32, 90, 65, 25])

# conditional statement using np.where
# result = np.where(condition, value_if_true, value_if_false) 

salary = np.array([25000, 45000, 60000, 30000])

result = np.where(salary > 40000, salary * 1.10, salary)

print(result)

# 6. Multiple conditions using np.select()
marks = np.array([95, 75, 55, 35, 85])
conditions = [
    marks >= 90,
    marks >= 75,
    marks >= 50
]

choices = [
    "Excellent",
    "Very Good",
    "Average"
]

result = np.select(conditions, choices, default="Fail")

print(result)

# boleean indiexing in 2d array
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(arr[arr > 50])

# Select rows based on a condition
# axis=1 checks each row.
# np.any() checks whether at least one element satisfies the condition.
# The entire matching row is selected.


result = arr[np.any(arr > 80, axis=1)]

print(result)

# np.any() → At least one element satisfies the condition.
# np.all() → Every element satisfies the condition

# level 2 
# Fancy indexing
arr = np.array([10, 20, 30, 40, 50])

print(arr[[0, 2, 4]])

# 2.2 Selecting multiple indices
arr = np.array([100, 200, 300, 400, 500])
indices = [1, 3, 4]
result = arr[indices]

print(result)


# 2.3 Fancy indexing in 2D arrays
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(arr[[0, 2]])

# Select specific columns:
print(arr[:, [0, 2]])

# Select specific row-column combinations:
print(arr[[0, 1, 2], [2, 1, 0]])  # choose specific element 

# np.ix()
# This is particularly useful when selecting combinations of rows and columns.
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

result = arr[np.ix_([0, 2], [0, 2])]

print(result) 

#  example
arr = np.array([10, 20, 30, 40])

result = arr[[0, 2]]

result[0] = 999

print(arr)
print(result)


# level_3 SORTING AND SEARCHING
# np.sort()
# asc order
arr = np.array([50, 10, 40, 20, 30])
print(np.sort(arr))

# descending order
arr = np.array([50, 10, 40, 20, 30])

result = np.sort(arr)[::-1]

print(result)

# Sorting a 2D array
arr = np.array([
    [30, 10, 20],
    [90, 70, 80]
])

print(np.sort(arr, axis=0)) # each column is sorted 
print(np.sort(arr, axis=1)) # each row is sorted
print(np.sort(arr, axis=None)) # sort flattened array


# np.argsort()
arr = np.array([50, 10, 40, 20])

result = np.argsort(arr)

print(result)


##  np.argsort()
# np.argsort() returns the indices that would sort the array.

arr = np.array([50, 10, 40, 20])
result = np.argsort(arr)
print(result)

# output [1 3 2 0]

# example
names = np.array(["A", "B", "C", "D"])
marks = np.array([50, 90, 70, 80])

indices = np.argsort(marks)

print(names[indices])
print(marks[indices])
# output ['A' 'C' 'D' 'B']
#        [50 70 80 90]

# np.argmax() and np.argmin()
arr = np.array([10, 50, 20, 90, 30])

print(np.argmax(arr))
print(np.argmin(arr))

# np.max() returns the maximum value.
# np.argmax() returns its index.
# np.min() returns the minimum value.
# np.argmin() returns its index.

arr = np.array([
    [10, 90, 30],
    [80, 20, 60]
])

print(np.argmax(arr, axis=1))
## [1 0] returns the indecies



#  np.searchsorted()
# Finds the position where an element should be inserted in a sorted array to maintain order.
arr = np.array([10, 20, 30, 40, 50])

print(np.searchsorted(arr, 35))

# output 3 it must be inserted in output 3

print(np.searchsorted(arr, [15, 35, 45]))
# we can give also multiple valUE

# 3.7 np.partition()
# Places the smallest elements before a specified partition position, without fully sorting the array.

arr = np.array([50, 10, 40, 20, 30])
print(np.partition(arr, 2))
# OUTPUT [20 10 30 40 50]

# SUB-LEVEL 4: UNIQUE VALUES
# Returns the distinct elements in an array.
arr = np.array([10, 20, 10, 30, 20, 40, 30])

print(np.unique(arr))
# [10 20 30 40] 

# 4.2 Return unique values and counts
arr = np.array([10, 20, 10, 30, 20, 10])

values, counts = np.unique(arr, return_counts=True)

print(values)
print(counts)

# 4.3 Return indices
arr = np.array([10, 20, 10, 30, 20])

values, indices = np.unique(arr, return_index=True)

print(values)
print(indices)
# OUTPUT
# [10 20 30]
# [0 1 3]

# 4.4 Return inverse indices
arr = np.array([10, 20, 10, 30, 20])

values, inverse = np.unique(arr, return_inverse=True)

print(values)
print(inverse)
# OUTPUT
# [10 20 30]
# [0 1 0 2 1]

# 4.5 Unique values in 2D arrays
# FOR ROW
arr = np.array([
    [10, 20],
    [10, 20],
    [30, 40]
])

print(np.unique(arr, axis=0))

# OUTPUT
# Here axis=0 treats each row as an individual unit.
# [[10 20]
#  [30 40]]

# FOR COLUMN
arr = np.array([
    [10, 20],
    [10, 20],
    [30, 40]
])

print(np.unique(arr, axis=1))
# Each column is treated as a unit.
# OUTPUT
# [[10 20]
#  [10 20]
#  [30 40]]


# 4.6 Frequency analysis example

purchases = np.array([
    "Mobile", "Laptop", "Mobile",
    "Tablet", "Laptop", "Mobile"
])

categories, counts = np.unique(
    purchases,
    return_counts=True
)

print(categories)
print(counts)

# OUTPUT
# ['Laptop' 'Mobile' 'Tablet']
# [2 3 1]


### SUB-LEVEL 5: RANDOM NUMBER GENERATION

rng = np.random.default_rng()
print(rng)


# The exact output is reproducible 
# when using the same NumPy version and generator settings.
# Here, rng is a random number generator object.
# 5.2 Random integers
# rng.integers(low, high, size)

rng = np.random.default_rng(42)
arr = rng.integers(1, 10, size=5)
print(arr)

# 5.3 Random floating-point numbers
rng = np.random.default_rng(42)

arr = rng.random(5)

print(arr)
# output
# [0.77395605 0.43887844 0.85859792 0.69736803 0.09417735]

# 5.4 Uniform distribution
# Output: five random floating-point values between 10 and 50.

rng = np.random.default_rng(42)

arr = rng.uniform(10, 50, size=5)

print(arr)

# 5.5 Normal distribution
# A normal distribution is a bell-shaped probability distribution.
# It is widely used in statistics and Machine Learning
rng = np.random.default_rng(42)

arr = rng.normal(
    loc=50,
    scale=10,
    size=5
)

print(arr)

# loc - mean
# scale = 10 mostly 68% elements fall around 40-60
# size = 5
# output - A normal distribution with mean 50 and standard deviation 10 is centered around 50.


# 5.7 Random choice
rng = np.random.default_rng(42)

arr = np.array([10, 20, 30, 40, 50])

print(rng.choice(arr, size=3))
print(rng.choice(arr, size=3, replace=False))
print(rng.choice(arr, size=3, replace=True))

# replace=True → An element may be selected multiple times.
# replace=False → An element cannot be selected more than once.

# 5.8 Shuffle and permutation
# suffle modifies the array in place

rng = np.random.default_rng(42)

arr = np.array([10, 20, 30, 40, 50])

rng.shuffle(arr)

print(arr)

# permutation returns a shuffled copy  or a permutation of indices
rng = np.random.default_rng(42)

arr = np.array([10, 20, 30, 40, 50])

print(rng.permutation(arr))

# 5.9 Random sampling in Machine Learning

rng = np.random.default_rng(42) # Permuted Congruential Generator 64-bit.
# print(rng)

data = np.arange(100) # data from 0-99
# print(data) 

indices = rng.permutation(len(data)) # permuted data from 1-99
# print(indices)

train_indices = indices[:80] #it produces 80 elements from 1-80
print(train_indices)

test_indices = indices[80:] # it produces 20 elements from 0-99
print(test_indices)

train_data = data[train_indices] # 80 
test_data = data[test_indices]# 20


print(len(train_data))
print(len(test_data))



# SUB-LEVEL 6: UNIVERSAL FUNCTIONS (UFUNCS)
# 6.1 What are Ufuncs?
# Ufunc stands for Universal Function.

arr = np.array([10, 20, 30, 40])

print(np.sqrt(arr))

# 6.2 Arithmetic ufuncs
a = np.array([10, 20, 30])
b = np.array([2, 4, 5])

print(np.add(a, b))
print(np.multiply(a, b))
print(np.divide(a, b))

# 6.3 Mathematical ufuncs
arr = np.array([1, 4, 9, 16])

print(np.sqrt(arr))
print(np.square(arr))

# 6.4 Comparison ufuncs
a = np.array([10, 20, 30])
b = np.array([15, 20, 25])

print(np.greater(a, b))
print(np.equal(a, b))
print(np.less(a, b))

# the output is in true or false

# 6.5 Logical ufuncs
a = np.array([True, False, True])
b = np.array([True, True, False])

print(np.logical_and(a, b))
print(np.logical_or(a, b))
print(np.logical_not(a))

# check the tuthy table

# 6.7 Ufuncs with 2D arrays
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(np.sum(arr, axis=0))
print(np.sum(arr, axis=1))


# 6.8 The out parameter
# The out parameter allows you to store the result in an existing array.

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

result = np.zeros(3, dtype=int)

np.add(a, b, out=result)

print(result)

# 6.9 The where parameter
# Allows you to perform an operation only where a condition is true.
a = np.array([10, 20, 30, 40])
b = np.array([2, 2, 2, 2])

result = np.zeros(4)

np.divide(a, b, out=result, where=a > 20)

print(result)