# Numpy : Numerical Python 
import numpy as np

# create array using numpy

arr1 = np.array([1, 2, 3, 4, 5])
print(arr1)
print(type(arr1))
print(arr1.shape) # single dimension

arr2 = np.array([[1, 2, 3, 4, 5]])
arr2 = arr2.reshape(1,5) # reshape my array to 1 row and 5 columns
print(arr2)
print(type(arr2))
print(arr2.shape) # two dimensions
 
arr3 = np.array([[1, 2, 3], [4, 5, 6]])
print(arr3)
print(type(arr3))
print(arr3.shape) # two dimensions

arr4 = np.arange(0,10,2)
print(arr4)
arr4 = arr4.reshape(5,1)
print(arr4)

arr5 = np.ones((3,4)) # an array with 3 rows and 4 columns and all values as 1
print(arr5)

# identify the shape of the array
arr6 = np.eye(4) # creates an identity matrix of size 4x4
print(arr6)

# Attributes of Numpy
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print("Array : ",arr)
print("Shape of Array : ",arr.shape) # (3,3)
print("No. of dimensions : ",arr.ndim) # 2
print("Size(number of elements) : ",arr.size) # 9
print("Data type : ",arr.dtype) # int64
print("Item size : ",arr.itemsize) # 8 bytes (64 bits)

# Vectorized Operations : return type is also array

arr7 = np.array([1,2,3,4,5])
arr8 = np.array([10,20,30,40,50])

# Element wise addition
print("Addition : ", arr7 + arr8)

# Element wise Subtraction
print("Subtraction : ", arr7 - arr8)

# Element wise Multiplication
print("Multiplication : ", arr7 * arr8)

# Element wise Division
print("Division : ", arr7 / arr8)

# Universal Functions
print("Square Root : ", np.sqrt(arr7))
print("Exponent : ", np.exp(arr7))
print("Logarithm : ", np.log(arr7))
print("Sine : ", np.sin(arr7))

# Slicing and Indexing

arr9 = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
print(arr9[0][0])
print(arr9[1:,2:]) # slicing of row then column
print(arr9[0:2,2:])

# Modify the array element
arr9[0][0] = 100
print(arr9)
arr9[1:,2:] = 200
print(arr9)

# Statistical Concept -- Normalization
# to have mean = 0 and standard deviation = 1
arr10 = np.array([1,2,3,4,5])
mean = np.mean(arr10)
std = np.std(arr10)
arr_normalized = (arr10 - mean) / std
print("Normalized Array : ", arr_normalized)

# Statistical operations:

print("Mean : ", np.mean(arr10))
print("Standard Deviation : ", np.std(arr10))
print("Variance : ", np.var(arr10))
print("Median : ", np.median(arr10))
print("Percentile (75th) : ", np.percentile(arr10, 75))

# logical Operations
data = np.array([1,2,3,4,5,6,7,8,9,10])
arr_logical = data > 5
print("Logical Array : ", arr_logical) # places true for element which statisfies the condition
# and false otherwise
# to get the values of the elements which satisfy the condition
print("Filtered Array : ", data[arr_logical])

print([data[(data >= 5) & (data <= 8)]]) 
print([data[(data >= 5) | (data <= 8)]])