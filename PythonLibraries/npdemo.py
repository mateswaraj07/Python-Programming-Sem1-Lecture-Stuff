import numpy as np
#create 1-d array
marks=np.array([10,20,30,40,50])
print(marks)

#create 2-d array
marks1=np.array([[15,43,44,75,72],
                 [12,34,56,78,90],
                 [11,22,33,44,55],
                 [10,20,30,40,50]])
print(marks1)

#understanding the properties of the array
print(marks.ndim) #dimension of the array -> gives the number of dimensions of the array
print(marks1.ndim) #dimension of the array -> gives the number of dimensions of the array
print(marks.shape) #shape of the array -> gives the number of rows and columns in the array
print(marks1.shape) #shape of the array -> gives the number of rows and columns in the array
print(marks.size) #size of the array -> gives the total number of elements in the array
print(marks1.size) #size of the array -> gives the total number of elements in the array
print(marks.dtype) #data type of the array -> gives the data type of the elements in the array