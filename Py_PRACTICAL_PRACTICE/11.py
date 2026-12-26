"""
1. *args: Used when we don't know how many positional arguments will be passed.
*args collects multiple positional arguments into a tuple.
"""
"""
Write a function average() that accepts any number of numeric arguments and returns their average.
"""
def average(*args):
    avg=sum(args)/len(args)
    return avg
print(average(10,20,30))

"""
**kwargs: **kwargs collects multiple keyword arguments into a dictionary.
"""
"""
Write a function display_student(**kwargs) that accepts student details and displays the dictionary.
Call it with:
- name = "Rahul"
- age = 22
- course = "MCA"
"""
def display_student(**kwargs):
    print(kwargs)
display_student(name="Rahul",age=22,course="MCA")

"""
Lambda Function: A lambda is a small, one-line anonymous function.
lambda arguments : expression
"""
#Create a lambda function that accepts two numbers and returns their sum.
#Call it with 10 and 20.
s=lambda a,b:a+b
print(s(10,20))

"""
map(): applies a function to every element in a sequence.
"""
"""
Using map() and lambda, convert every number in this list into its cube:
numbers = [2, 3, 4, 5]
"""
numbers=[2,3,4,5]
print(list(map(lambda n:n*n*n,numbers)))

"""
filter(): selects only the elements that satisfy a condition.
"""
"""
Using filter() and lambda, extract all numbers greater than 10.
numbers = [5, 12, 8, 20, 15, 3]
"""
numbers = [5, 12, 8, 20, 15, 3]
print(list(filter(lambda n:n>10,numbers)))

"""
reduce(): repeatedly combines elements to produce one final result.
module-> from functools import reduce
"""
"""
Using reduce(), find the product of all numbers in this list:
numbers = [2, 3, 4, 5]
"""
from functools import reduce
numbers = [2, 3, 4, 5]
res=reduce(lambda a,b:a*b,numbers)
print(res)