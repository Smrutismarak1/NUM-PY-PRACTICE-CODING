# #Q1 BASIC BOLLEAN FILTEREING
import numpy as np
# # Extract all even numbers.
# arr = np.arange(21)
# print(np.where (arr % 2 == 0))

# # alternate way
# result = arr[arr % 2 == 0]
# print(result)

# # Extract all odd numbers.
# result_odd = arr[arr % 2 != 0]
# print(result_odd)

# # Extract all numbers greater than 50.
# result_greter_50 = arr[arr > 50]
# print(result_greter_50)


# # Extract all numbers less than 25.
# result_less_than_25 = arr[arr < 25]
# print(result_less_than_25)

# # Q2. Multiple Conditions
# arr = np.array([12, 25, 38, 45, 52, 65, 78, 90])
# # Extract numbers between 30 and 70.
# result_1 = arr[(arr >30) & (arr < 70)]
# print(result_1)

# # Extract numbers below 20 OR above 75.
# result_2 = arr[(arr < 20)| (arr > 75)]
# print(result_2)

# # Extract numbers divisible by both 2 and 3.
# result_3 = arr [(arr % 2 == 0) | (arr % 3== 0)]
# print(result_3)

# # Extract numbers that are NOT greater than 50.
# result_4 = arr[~(arr > 50)]
# print(result_4)


# # Q3. Conditional Replacement
# arr = np.array([-10, 20, -5, 40, 0, 60, -30])

# # Replace negative numbers with zero.
# # np.where(condition, value_if_true, value_if_false)
# result_1 = np.where( arr < 0 ,0 ,arr)
# print(result_1)

# # Replace zeros with 100.
# result_2 = np.where (arr == 100 ,100,arr)
# print(result_2)

# # Replace numbers greater than 40 with 999.
# result_3 = np.where(arr > 40,999,arr)
# print(result_3)

# # Create a new array where positive numbers become 1 and non-positive numbers become 0.

# result_4 = np.where(arr > 0 ,1,0)
# print(result_4)

# # Q4. Student Grading System
# marks = np.array([95, 82, 67, 45, 30, 88, 76, 55])

# conditions = [
#     marks >= 90,
#     marks >= 75,
#     marks >= 60,
#     marks >= 40
# ]

# grades = [
#     'A',
#     'B',
#     'C',
#     'D',
# ]

# result = np.select(conditions,grades, default = 'fail')
# unique_grades ,counts = np.unique(result,return_counts = True)
# grade_count = {
#     str(grade): int(count)
#     for grade, count in zip(unique_grades, counts)
# }
# passed_students = result[result != 'fail']
# passed_count = len(passed_students)
# passed_percentage = (len(passed_students)/ len(marks)) * 100
# print(result)
# print(grade_count)
# print(passed_students)
# print(passed_count)
# print(passed_percentage)



# # import numpy as np

# # Student marks
# marks = np.array([95, 82, 67, 45, 30, 88, 76, 55])

# # 1. Define conditions
# conditions = [
#     marks >= 90,
#     marks >= 75,
#     marks >= 60,
#     marks >= 40
# ]

# # 2. Define grades
# grades = ['A', 'B', 'C', 'D']

# # 3. Assign grades
# result = np.select(conditions, grades, default='Fail')

# # 4. Count students in each grade
# unique_grades, counts = np.unique(result, return_counts=True)

# grade_count = {
#     str(grade): int(count)
#     for grade, count in zip(unique_grades, counts)
# }

# # 5. Find passed students
# passed_mask = result != 'Fail'

# passed_students = marks[passed_mask]

# # 6. Calculate pass count
# passed_count = np.sum(passed_mask)

# # 7. Calculate pass percentage
# pass_percentage = (passed_count / len(marks)) * 100

# # 8. Display results
# print("Grades:", result)
# print("Grade Count:", grade_count)
# print("Passed Students:", passed_students)
# print("Total Passed:", passed_count)
# print("Pass Percentage:", pass_percentage)


# # Q5. Real-World Customer Filtering
# customers = np.array([
#     [101, 25000, 25],
#     [102, 60000, 35],
#     [103, 15000, 22],
#     [104, 80000, 45],
#     [105, 45000, 30],
#     [106, 90000, 50]
# ])

# # Customers spending above ₹40,000.
# result_1 = customers[customers[:, 1] > 40000,0]
# print(result_1)
# # Customers older than 30.
# result_2 = customers[customers[:,2]> 30,0]
# print(result_2)
# # Customers older than 25 AND spending above ₹40,000.
# result_3 = customers[(customers[:,2]>25) & (customers[:,1]> 40000),0]
# print(result_3)
# # Customers who satisfy either condition.
# result_4 = customers[(customers[:,2]>25) | (customers[:,1]> 40000),0]
# print(result_4)
# # Count customers who satisfy both conditions.
# result_5 = len(result_3)
# print(result_5)


# import numpy as np

# # 1. Optimized code & cleaned 

# customers = np.array([
#     [101, 25000, 25],
#     [102, 60000, 35],
#     [103, 15000, 22],
#     [104, 80000, 45],
#     [105, 45000, 30],
#     [106, 90000, 50]
# ])

# # Extract columns
# customer_id = customers[:, 0]
# spending = customers[:, 1]
# age = customers[:, 2]

# # Create reusable conditions
# high_spending = spending > 40000
# older_than_30 = age > 30
# older_than_25 = age > 25

# # Q1: Customers spending above 40000
# result_1 = customer_id[high_spending]

# # Q2: Customers older than 30
# result_2 = customer_id[older_than_30]

# # Q3: Older than 25 AND spending above 40000
# condition_3 = older_than_25 & high_spending
# result_3 = customer_id[condition_3]

# # Q4: Either condition
# condition_4 = older_than_25 | high_spending
# result_4 = customer_id[condition_4]

# # Q5: Count customers satisfying both conditions
# result_5 = np.count_nonzero(condition_3)

# print("Q1:", result_1)
# print("Q2:", result_2)
# print("Q3:", result_3)
# print("Q4:", result_4)
# print("Q5:", result_5)

# # Q6. Basic Fancy Indexing
# arr = np.array([10, 20, 30, 40, 50, 60, 70, 80])
# # Extract elements at indices [0, 3, 5].
# result1 = arr[[0,3,5]]


# print(result1)
# # Extract elements at indices [1, 2, 6, 7].
# result2 = arr[[1,2,6,7]]
# print(result2)

# # Extract indices [0, 0, 2, 2, 4].
# result3 = arr[[0, 0, 2, 2, 4]]
# # Extract elements in reverse index order using fancy ind
# print(arr[::-1])

# # Q7. Row Selection
# arr = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90],
#     [100, 110, 120],
#     [130, 140, 150]
# ])
# # Select rows 0, 2 and 4.
# result_1 = arr[[0,2,4]]
# print(result_1)

# # Select rows 1 and 3.
# result_2 = arr[[1,3]]
# print(result_2)

# # Select rows in the order 4, 2, 0.
# result_3 = arr[[4,2,0]]
# print(result_3)

# # Select the first and last rows.
# result_4 = arr[[0,-1]]

# ## alternte way
# result = np.take(arr, [0, 2, 4], axis=0)

# print(result)

# # Q8. Column Selection
# # using the saame array
# import numpy as np

# arr = np.array([
#     [10, 20, 30, 40, 50, 60],
#     [11, 21, 31, 41, 51, 61],
#     [12, 22, 32, 42, 52, 62],
#     [13, 23, 33, 43, 53, 63],
#     [14, 24, 34, 44, 54, 64],
#     [15, 25, 35, 45, 55, 65]
# ])

# print(arr)

# # Extract columns 0 and 3.
# print(arr[:,[0,3]])

# # Extract columns 1, 2 and 4.
# print(arr[:,[1,2,3]])

# # Reverse the column order.
# print(arr[:,::-1])

# # Select rows 0, 2, 4 and columns 1, 3, 5 using paired indexing.
# print(arr[[0,2,4],[1,3,5]])  # the output will be [20 42 64]

# # to select specific rows and column
# print(arr[np.ix_([0,2,4],[1,3,5])])


# # Q9. Master np.ix_()
# arr = np.arange(1, 101).reshape(10, 10)


# # Select rows [0, 2, 4] and columns [1, 3, 5].
# print(arr[np.ix_([0,2,4],[1,3,5])])

# # Select rows [1, 5, 8] and columns [0, 4, 9].
# print(arr[np.ix_([1,5,8],[0,4,9])])

# # Extract a 3 × 3 submatrix
# print(arr[np.ix_([2,3,4],[2,3,4])])


# # Q10. Copy vs View

# arr = np.arange(1, 11)

# # Create a slice from index 2 to 7.
# result = arr[2:8].copy()
# print(result)

# # Create a fancy-indexed array using [2, 3, 4, 5, 6].
# result_1 = arr[[2, 3, 4, 5, 6]]
# print(result_1)

# # Modify both extracted arrays.

# result[0] = 999
# result_1[0] = 888

# # Check original array
# print("Original:", arr)
# print("View:", result)
# print("Fancy Indexing Copy:", result_1)

# # Q11. Sorting Mastery
# arr = np.array([45, 12, 89, 34, 67, 23, 90, 10])

# # Sort ascending.
# print(np.sort(arr))
# # Sort descending. 
# print(np.sort(arr)[::-1])
# # Sort without modifying the original.
# result = np.sort(arr).copy()
# print(result)
# print(arr)

# # Find the three largest values.
# result_2 = (np.sort(arr)[-3:][::-1])
# print(result_2)

# # Q12 2d sorting

# arr = np.array([
#     [40, 10, 30],
#     [90, 60, 80],
#     [20, 50, 70]
# ])

# # Sort row-wise.
# print(np.sort(arr,axis =1))
# # Sort column-wise.
# print(np.sort(arr,axis =0))

# # Flatten and sort.
# print(np.sort(arr,axis = None))

# # Find maximum in each row.
# print(np.min(arr,axis =1))

# # Find minimum in each column.
# print(np.min(arr,axis =0))

# # Q13. Student Ranking Using argsort
# names = np.array(["A", "B", "C", "D", "E"])

# marks = np.array([75, 90, 45, 85, 60])

# # Find indices that sort marks ascending.
# print(np.argsort(marks))

# # Display students in ascending order.
# index = np.argsort(marks)

# print(names[index])
# print(marks[index])

# # Display students in descending order.
# index = np.argsort(marks)[::-1]

# print(names[index])
# print(marks[index])

# # Find the top two students.
# index = np.argsort(marks)[::-1][:2]

# print(names[index])
# print(marks[index])

# # Display names alongside their marks.
# index = np.argsort(marks)

# sorted_names = names[index]
# sorted_marks = marks[index]

# for name, mark in zip(sorted_names, sorted_marks):
#     print(name, mark)

# # Q14. Searching Operations
# arr = np.array([10, 20, 30, 40, 50, 60, 70])

# # Find maximum and minimum indices.
# print(np.argmin(arr))
# print(np.argmax(arr))

# # Find insertion position of 35.
# print(np.searchsorted(arr,35))

# # Find insertion positions of [15, 25, 55, 75].

# print(np.searchsorted(arr,[15, 25, 55, 75]))

# # Find indices of values greater than 40.
# print(np.where(arr> 40)[0])

# # Q15. Advanced Top-K Problem

# arr = np.array([45, 90, 12, 78, 99, 34, 67, 88, 56])
# # Find the three smallest values using np.partition().
# print(np.partition(arr,3)[:3])

# # Find the three largest values.
# print(np.partition(arr,-3)[-3:])

# # Sort those three largest values in descending order.
# print(np.sort(np.partition(arr, -3)[-3:])[::-1])


# # Compare np.partition() with np.sort().
# print(np.sort(arr))
# print(np.partition(arr,3))


# # Part 4 – Unique Values (Q16–Q20)
# # Q16 UNIQUE VALUES
# arr = np.array([10, 20, 10, 30, 40, 20, 50, 30])
# # Find unique values.
# print(np.unique(arr))

# # Count unique values.
# unique,count = np.unique(arr,return_counts = True)
# print(unique)
# print(count)
# # Find how many duplicate occurrences exist.
# only_duplicate = count >= 2
# print(only_duplicate)

# # Return unique values in ascending order.
# print(np.sort(unique))


# # Q17. Frequency Analysis
# arr = np.array([10, 20, 10, 30, 20, 10, 40, 30, 10])
# # Find unique values and counts.
# unique,count = np.unique(arr,return_counts = True)
# print(unique)
# print(count)

# # Find the most frequent value.
# index = np.argmax(count)
# mostfrequent = unique[index]
# print(mostfrequent)

# # Find the least frequent value.
# index = np.argmin(count)
# leastfrequent = unique[index]
# print(leastfrequent)

# # Calculate frequency percentages.
# frequency_percentage = [int(x/len(arr)*100) for x in count]
# print(frequency_percentage)

# # Q18. First Occurrence Indices

# arr = np.array([50, 20, 50, 30, 20, 40, 30])

# # Find unique values.
# unique = np.unique(arr)
# print(unique)

# # Find their first occurrence indices.
# uniques,indices = np.unique(arr,return_index= True)
# print(indices)

# # Extract the original elements using those indices.
# print(arr[indices])

# # Explain return_index=True.
# # it returns the index , where the orignaly placed 


# # Q19. Inverse Indices
# arr = np.array([10, 20, 10, 30, 20, 40])
# # Find unique values and inverse indices.
# unique , inverse = np.unique(arr,return_inverse=True)
# print(unique)
# print(inverse)
# # Reconstruct the original array.
# reconstructed = unique[inverse]
# print(reconstructed)

# # Explain how inverse indices map elements.

# # Verify your reconstruction using np.array_equal().
# print(np.array_equal(arr, reconstructed))


# # Q20. Unique Values in 2D
# arr = np.array([
#     [10, 20, 30],
#     [10, 20, 30],
#     [40, 50, 60],
#     [10, 20, 30],
#     [70, 80, 90]
# ])

# # Find unique rows.
# unique_row = np.unique(arr,axis = 0)
# print(unique_row)

# # Find unique columns.
# unique_column = np.unique(arr,axis = 1)
# print(unique_column)

# # Count unique rows.
# unique_row , counts= np.unique(arr,axis = 0,return_counts=True)
# print(unique_row)
# print(counts)

# # Explain axis=0 and axis=1.
# # axis zero searches rowwise and one searches column wise


# # Q21. Random Numbers
# # Using np.random.default_rng():
# # - Generate 10 random integers between 1 and 100.
# rng1 = np.random.default_rng(42)
# randomnumbers= rng1.integers(1,10,size = 100)
# print(randomnumbers)

# # - Generate 20 random floating-point values.
# rng2 = np.random.default_rng(42)
# random_floats= rng2.random(20)
# print(random_floats)

# # - Generate a 5 × 5 random integer matrix.
# matrix_5_X_5 = rng2.integers(1,10,size =(5,5))
# print(matrix_5_X_5)

# # - Generate random values between 50 and 100.
# rng3 = np.random.default_rng(46)
# random_values = rng3.integers(50,101,size = 50)
# print(random_values)


# Q22. Probability Distributions

# Generate 1,000 values from:
# - Uniform distribution.
# A uniform distribution means every value within a
#  specified interval has an equal probability of being selected.

rng = np.random.default_rng(45)
uniform_values= rng.uniform(1,1001,size = 1000)
print(uniform_values)
print(uniform_values.mean())

# - Normal distribution with mean 100 and standard deviation 15.
normal_distribution = rng.normal(
    loc = 100,
    scale= 15,
    size = 1000
)
print(normal_distribution)

# For each dataset:
# - Calculate mean.
print(np.mean(uniform_values))
print(np.mean(normal_distribution))

# - Calculate median.
print(np.median(uniform_values))
print(np.median(normal_distribution))

# - Calculate standard deviation.
print(np.std(uniform_values))
print(np.std(normal_distribution))

# comparision
# -- for uniform distribution
# What happens?
# - Values are spread relatively evenly across the entire range.
# - There is no central point where values must concentrate.
# - The mean should be approximately 501.

# for normal distribution
# What happens?
# - Most values concentrate around 100.
# - Fewer values appear far away from 100.
# - The mean should be approximately 100.
# - Standard deviation should be approximately 15.


# difference between uniform distribution and normal distribution
##  uniform distribution
# -- Equal probability density across the interval
# -- flat-shaped graph
# -- random numbers between 0 and 10


## Normal distribution
# -- values cluste around the mean
# -- bell-shaped graph
# -- Heights of people (approximately)


# standard deviation
# Standard Deviation (STD) tells us how far data values 
# are spread out from their average (mean).
# - Low STD: Values are close to the average.
# - High STD: Values are far from the average.

