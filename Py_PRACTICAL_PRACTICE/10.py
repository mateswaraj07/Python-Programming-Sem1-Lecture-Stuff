"""
Data Types, Operators, List Comprehension, Dictionary Comprehension.
Let's start with one concept: List Comprehension.
It is a short way to create a list using a loop.
Normal method:
squares = []
for i in range(1, 6):
    squares.append(i * i)
print(squares)
List comprehension: [expression for variable in sequence if condition]
squares = [i * i for i in range(1, 6)]
print(squares)
Both give:
[1, 4, 9, 16, 25]
Question: 
Using list comprehension, create a list of even numbers from 1 to 20.
"""
even=[n for n in range(1,21) if n%2==0]
print(even)

# Using list comprehension, create a list of squares of odd numbers from 1 to 15.
odd_sq=[n*n for n in range(1,16) if n%2!=0]
print(odd_sq)

#Using list comprehension, create a list from 1 to 10 where:
#- Even numbers are stored as their square.
#- Odd numbers are stored as their cube.
result = [n*n if n%2==0 else n*n*n for n in range(1,11)]
print(result)

"""Dictionary Comprehension"""
"""It creates a dictionary in a short way.
Example: Create a dictionary containing numbers and their squares.
squares = {n: n*n for n in range(1,6)}
print(squares)
Output:
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}"""
#Using dictionary comprehension, create a dictionary where numbers from 1 to 5 are keys and their cubes are values.
cubes={n:n*n*n for n in range(1,6)}
print(cubes)