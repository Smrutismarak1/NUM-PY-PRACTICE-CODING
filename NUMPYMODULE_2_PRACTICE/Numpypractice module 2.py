import numpy as np

# numpy practice
import numpy as np
a = np.array([10,20,30])
b = np.array([1,2,3])
print(a**b)
print(a / b)
print(a%b)

# power of 2
import numpy as np
a = np.array([10,20,30])
print(a**2)

# broadcasting

a = np.array([
    [10],
    [20],
    [30]
])
b = np.array([1,2,3])
print(a+b)

# universal fuction
# squaare root
a = np.array([1,4,9,16])
print(np.sqrt(a))


# round the float data
prices = np.array([100.25,200.75,300.45])
print(np.round(prices))

# Aggregate operation
# sum,mean,max,min,median,max,min,std,var,argmax,argmin

sales = np.array([600, 200, 300, 400, 500])
print(np.sum(sales))
print(np.mean(sales))
print(np.max(sales))
print(np.min(sales))
print(np.median(sales))
print(np.std(sales))
print(np.var(sales))
print(np.argmax(sales))
print(np.argmin(sales))




import numpy as np
# ### Question 1 – Basic Indexing


# arr = np.array([12, 24, 36, 48, 60, 72, 84, 96, 108, 120])

# print(arr[0])
# print(arr[4])
# print(arr[-1])
# print(arr[-3])
# print(arr[2])
# print(arr[5])
# print(arr[8])


# # Question 2 – Slicing Mastery
# # Extract:
# # 1. First five elements.
# # 2. Last four elements.
# # 3. Elements from index 2 to index 7.
# # 4. Every second element.
# # 5. Every third element starting from index 1.
# # 6. Reverse the entire array.
# # 7. Extract the elements [30, 40, 50, 60] using negative indices.
# arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
# print(arr[:5])
# print(arr[-4:])
# print(arr[2:8])
# print(arr[::2])
# print(arr[1::3])
# print(arr[-1: 1:-1])
# print(arr[-8:-4])

# # Question 3 – Advanced 1D Slicing

# # Perform:
# # 1. Extract all even-positioned elements (indices 0, 2, 4...).
# # 2. Extract all odd-positioned elements (indices 1, 3, 5...).
# # 3. Extract the last 10 elements in reverse order.
# # 4. Extract elements from index 15 to index 5 in reverse order.
# # 5. Extract every second element in reverse order.
# # 6. Extract elements from 5 through 15 (inclusive, by value).
# arr = np.arange(1, 21)
# print(arr[1::2])
# print(arr[::2])
# print(arr[-1:-11:-1])
# print(arr[15:5:-1])
# print(arr[-1::-2])
# print(arr[5:16])


# # Q4 --2D INDEXING AND SLICING
# # Perform:
# # 1. Print the element 60.
# # 2. Print the element 120.
# # 3. Extract the first row.
# # 4. Extract the last row.
# # 5. Extract the second column.
# # 6. Extract the last column.
# # 7. Extract the first element of the last row.
# # 8. Extract the last element of the first row.

# arr = np.array([
#     [10, 20, 30, 40],
#     [50, 60, 70, 80],
#     [90, 100, 110, 120],
#     [130, 140, 150, 160]
# ])

# print(arr[1,1])
# print(arr[2,-1])
# print(arr[0])
# print(arr[-1])
# print(arr[:,1])
# print(arr[:,-1])
# print(arr[3,0])
# print(arr[0,-1])

# # Question 5 – 2D Slicing

# # Using the same 4 × 4 array from Question 4:
# # 1. Extract the first two rows.
# # 2. Extract the last two columns.
# # 3. Extract the first three rows and first two columns.
# # 4. Extract the middle 2 × 2 matrix.
# # 5. Extract the second and third rows.
# # 6. Extract all rows but only the third column.
# # 7. Extract the first two rows and last two columns.
# # Concepts: Row slicing, column slicing, matrix extraction.

# arr = np.array([
#     [10, 20, 30, 40],
#     [50, 60, 70, 80],
#     [90, 100, 110, 120],
#     [130, 140, 150, 160]
# ])

# print(arr[(0,1),:])
# print(arr[(-1,-2),:])
# print(arr[1:3, 1:3])
# print(arr[0:2,2:4])

# # Question 6 – Advanced 2D Slicing
# Perform:
# 1. Extract the first three rows and first three columns.
# 2. Extract the last three rows and last three columns.
# 3. Extract alternate rows.
# 4. Extract alternate columns.
# 5. Reverse the rows.
# 6. Reverse the columns.
# 7. Extract a 3 × 3 matrix from the center.
# 8. Extract the last two rows in reverse column order.
# Concepts: Multidimensional slicing, step slicing and reverse slicing.
# [[ 1  2  3  4  5  6]
#  [ 7  8  9 10 11 12]
#  [13 14 15 16 17 18]
#  [19 20 21 22 23 24]
#  [25 26 27 28 29 30]
#  [31 32 33 34 35 36]]
# arr = np.arange(1, 37).reshape(6, 6)

# print(arr[:3,:3])
# print(arr[-3:,-3:])
# print(arr[:,::2])
# print(arr[::2,:])
# print(arr[::-1,:])
# print(arr[:,::-1])
# print(arr[1:4,1:4])
# print(arr[1:4,1:4])
# print(arr[-2:, ::-1])

import numpy as np

# joining arrays

a = np.array([10,20,30])
b = np.array([40,50,60])

result = np.concatenate((a,b))
# created a 1D array vertically
print(result) 

# Understanding concatenate()


# joining 2d arrays vertically

a = np.array([[10,20],
             [30,40]])
b = np.array([[80,50],
             [60,70]])
# there shapes are both (2,2)
result = np.concatenate((a,b), axis =0)
# the new shape is (4,2)
print(result)

# joining 2d arrays horizontally

a = np.array([[10,20],
             [30,40]])
b = np.array([[80,50],
             [60,70]])
# there shapes are both (2,2)
result = np.concatenate((a,b), axis =1)
# the new shape is (4,2)
print(result)


# this array can not be concatenate along axis = 0
a = np.array([[1, 2],
              [3, 4]])

b = np.array([[5, 6,8]])
result = np.concatenate((a,b),axis = 1)
print(result)

# 3. Understanding vstack() and hstack()
# A. vstack() – Vertical stacking
# similar as joining as axis - 0 row wise 
a = np.array([1, 2, 3])

b = np.array([4, 5, 6])

result = np.vstack((a, b))

print(result)


# B. hstack() – Horizontal stacking
# same ad joining axis = 1
a = np.array([1, 2, 3])

b = np.array([4, 5, 6])

result = np.hstack((a, b))

print(result)

# hstack for 2d array
a = np.array([[1, 2],
              [3, 4]])

b = np.array([[5, 6],
              [7, 8]])

print(np.hstack((a, b)))
# output
# [[1 2 5 6]
#  [3 4 7 8]]

# 4. Understanding stack()
# The main difference: stack() creates a new axis.
# shape = (3,)
# output is [[10 20 30]
            #  [40 50 60]]
a = np.array([10, 20, 30])

b = np.array([40, 50, 60])

result = np.stack((a, b), axis=0)

print(result)

# stack vertically
# output
# [[10 40]
#  [20 50]
#  [30 60]]
a = np.array([10, 20, 30])

b = np.array([40, 50, 60])

result = np.stack((a, b), axis=1)

print(result)

# c. dstack()
# combines arrays along the third axis
# create 3d array
a = np.array([1,2,3])
b = np.array([6,2,4])

result = np.dstack((a,b))

print(result)
