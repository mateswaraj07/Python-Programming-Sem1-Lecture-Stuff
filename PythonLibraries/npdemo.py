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


#Array functions
print(np.zeros((3,4))) #creates an array of zeros with 3 rows and 4 columns
print(np.ones((2,3))) #creates an array of ones with 2 rows and 3 columns
print(np.arange(1,10,2)) #creates an array of numbers from 1 to 10 with a step of 2
print(np.arange(1,10)) #creates an array of numbers from 1 to 10 with a step of 1
print(np.linspace(0,100,5)) #creates an array of 5 numbers from 0 to 100 with equal spacing

#Indexing and slicing
marks=np.array([10,20,30,40,50])
print(marks[0]) #prints the first element of the array
print(marks[1:4]) #prints elements from index 1 to 3
print(marks[:3]) #prints elements from the beginning to index 2
print(marks[3:5]) #prints elements from index 3 to 4

marks=np.array([[15,43,44,75,72],
                [12,34,56,78,90],
                [11,22,33,44,55],
                [10,20,30,40,50]])
print(marks[0,0]) #prints the first element of the first row
print(marks[1,2]) #prints the third element of the second row
print(marks[2,1:4]) #prints elements from index 1 to 3 of the third row
print(marks[3,:]) #prints all elements of the fourth row
print(marks[:,2]) #prints all elements of the third column
print(marks[1:3,1:4]) #prints elements from index 1 to 2 of rows and index 1 to 3 of columns

#Mathematical operations
marks1=np.array([[15,43,44,75,72],
                 [12,34,56,78,90],
                 [11,22,33,44,55],
                 [10,20,30,40,50]])
print(marks1+10) #adds 10 to each element of the array
print(marks1-10) #subtracts 10 from each element of the array
print(marks1*2) #multiplies each element of the array by 2
print(marks1/2) #divides each element of the array by 2

#Aggregate functions
print(np.sum(marks1)) #prints the sum of all elements of the array
print(np.mean(marks1)) #prints the mean of all elements of the array
print(np.median(marks1)) #prints the median of all elements of the array
print(np.std(marks1)) #prints the standard deviation of all elements of the array
print(np.min(marks1)) #prints the minimum element of the array
print(np.max(marks1)) #prints the maximum element of the array
print(np.argmin(marks1)) #prints the index of the minimum element of the array
print(np.argmax(marks1)) #prints the index of the maximum element of the array
print(np.sort(marks1)) #sorts the array in ascending order
print(np.unique(marks1)) #prints the unique elements of the array
print(np.where(marks1>50)) #prints the indices of the elements greater than 50
print(np.count_nonzero(marks1>50)) #prints the count of the elements greater than 50
print(np.nonzero(marks1>50)) #prints the indices of the elements greater than 50
print(np.all(marks1>50)) #checks if all elements are greater than 50
print(np.any(marks1>50)) #checks if any element is greater than 50

#Axis operations
print(np.sum(marks1,axis=0)) #prints the sum of each column
print(np.sum(marks1,axis=1)) #prints the sum of each row
print(np.mean(marks1,axis=0)) #prints the mean of each column
print(np.mean(marks1,axis=1)) #prints the mean of each row
print(marks1.T) #transposes the array
print(marks1.sum(axis=0)) #prints the sum of each column
print(marks1.sum(axis=1)) #prints the sum of each row