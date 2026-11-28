import numpy as np
# # Question 1 – Arithmetic Operations
# a = np.array([10, 20, 30, 40, 50])
# b = np.array([2, 4, 5, 8, 10])

# result0 = np.add(a,b)
# result1 = np.subtract(a,b)
# result2 = np.multiply(a,b)
# result3 = np.divide(a,b)
# result4 = np.floor_divide(a,b)
# result5 = np.mod(a,b)
# result6 = np.power(a,b)

# print(result0)
# print(result1)
# print(result2)
# print(result3)
# print(result4)
# print(result5)
# print(result6)

# # Question 2 – Broadcasting
# # Perform:
# # 1. Add both arrays.
# # 2. Multiply both arrays.
# # 3. Subtract b from a.
# # 4. Print the resulting shapes.
# # 5. Explain how broadcasting works here.
# # 6. What happens if a has shape (3, 2) and b has shape (4,)?


# import numpy as np

# a = np.array([[10],
#               [20],
#               [30]])

# b = np.array([1, 2, 3])

# # Addition
# result = np.add(a, b)

# # Multiplication
# result1 = np.multiply(a, b)

# # Subtraction
# result2 = np.subtract(a, b)

# # Print results
# print("Addition:")
# print(result)

# print("Multiplication:")
# print(result1)

# print("Subtraction:")
# print(result2)

# # Print shapes
# print("Addition shape:", result.shape)
# print("Multiplication shape:", result1.shape)
# print("Subtraction shape:", result2.shape)

# # Question 3 – Aggregate Operations and Axis
# data = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# b = data.flatten()
# print(f"Total sum: {np.sum(data)}")
# print(f"Total mean: {np.mean(data)}")
# print(f"Total Maximum: {np.max(data)}")
# print(f"Total Minimum: {np.min(data)}")
# print(f"Sum of 1st row: {np.sum(data[0,:])}")
# print(f"Sum of every row: {np.sum(data,axis = 1)}")
# print(f"Sum of every column: {np.sum(data,axis = 0)}")
# print(f"Mean of every row: {np.mean(data,axis = 1)}")
# print(f"Mean of every column: {np.mean(data,axis = 0)}")
# # arg max is for maximum index for the array
# print(f"Index of maximum in flattened array: {np.argmax(b)}")

# # Question 4 – Indexing and Negative Indexing
# # Extract:
# # 1. First element.
# # 2. Fifth element.
# # 3. Last element.
# # 4. Third-last element.
# # 5. Elements at indices 2, 5 and 8.
# # 6. First and last three elements.
# # Concepts: Positive indexing, negative indexing, fancy indexing.
# arr = np.array([12, 24, 36, 48, 60, 72, 84, 96, 108, 120])

# print(arr[0])
# print(arr[5])
# print(arr[-1])
# print(arr[-3])
# print(arr[[2,5,8]])
# print(arr[:3])
# print(arr[-3:])

#Question 5 – Slicing Mastery
import numpy as np

# # Question 5 - Slicing Mastery

# arr = np.arange(1, 21)

# # 1. First five elements
# print(arr[:5])

# # 2. Last five elements
# print(arr[-5:])

# # 3. Elements from index 4 to 12
# print(arr[4:13])

# # 4. Every second element
# print(arr[::2])

# # 5. Every third element starting at index 1
# print(arr[1::3])

# # 6. Reverse the entire array
# print(arr[::-1])

# # 7. Last 10 elements in reverse order
# print(arr[-1:-11:-1])

# # 8. Values from 5 to 15 inclusive
# print(arr[4:15])


# #Q6 2D Indexing and Slicing
# # array[row_start:row_stop, column_start:column_stop]
# # Extract the middle element.
# # Extract the second row.
# # Extract the third column.
# # Extract the first three rows.
# # Extract the last three columns.
# # Extract a 3 × 3 matrix from the top-left corner.
# # Extract the middle 2 × 2 matrix.
# # Reverse the rows.
# # Reverse the columns.
# arr = np.arange(1, 37).reshape(6, 6)
# print(arr)
# print(arr[2:4,2:4])
# print(arr[3:,3:])
# print(arr[::2,:])
# print(arr[:,3:])
# print(arr[2:5,1:4])
# print(arr[4::,::-1])

# Question 7 – Boolean Indexing
# Consider a bank transaction dataset:
# Extract transactions greater than ₹40,000.
# Extract transactions below ₹10,000.
# Extract transactions between ₹10,000 and ₹60,000 (inclusive).
# Extract transactions greater than ₹50,000 OR below ₹5,000.
# Extract transactions NOT greater than ₹50,000.
# Replace all transactions below ₹10,000 with zero in the original array.

transactions = np.array([
    500, 12000, 45000, 8000,
    75000, 2000, 90000, 35000,
    60000, 150000
])
result = transactions[transactions>40000]
result1 = transactions[transactions<40000]
result2 = transactions[(transactions>10000) & (transactions<60000)]
result3 = transactions[(transactions>50000) | (transactions<5000)]
result4 = transactions[transactions<50000]
result5 = transactions[transactions<50000]
result5 = transactions[transactions<10000] = 0
print(transactions > 40000)
print(result)
print(result1)
print(result2)
print(result3)
print(result4)
print(transactions)

# Question 8 – Fancy Indexing
# Extract elements at positions (0, 0), (1, 2), (2, 3).
# Extract elements at positions (0, 3), (2, 1), (3, 0).
# Extract rows 0, 2 and 3 in that order.
# Extract columns 1 and 3.
# Extract elements at positions (0, 1), (1, 2), (2, 3), (3, 0).

arr = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]
])

print(arr[0,0])
print(arr[1,2])
print(arr[2,3])
print(arr[0,3])
print(arr[2,1])
print(arr[3,0])
print(arr[0,:])
print(arr[2,:])
print(arr[3,:])
print(arr[:,1])
print(arr[:,3])
print(arr[0,1])
print(arr[1,2])
print(arr[2,3])
print(arr[3,0])

# Question 9 – Student Performance Analysis
# Extract all student IDs.
# Extract all Python marks.
# Extract complete records of students whose Maths marks are above 80.
# Extract students whose Python marks are above 80 AND SQL marks are above 80.
# Extract the first three students' complete records.
# Extract the last two students' records.
# Find students who scored below 60 in any subject.
# Extract the Maths and SQL columns together.
students = np.array([
    [101, 85, 90, 78],
    [102, 65, 75, 80],
    [103, 95, 92, 96],
    [104, 45, 55, 60],
    [105, 88, 82, 91],
    [106, 72, 68, 75]
])

result = students[students[:,1]>80]
print(students[:,0])
print(students[:,2])
print(result)


arr = np.array([50, 10, 40, 20, 30])

print(np.partition(arr, 2))
# First 3 positions contain the 3 smallest values.
# Their internal order is not guaranteed.