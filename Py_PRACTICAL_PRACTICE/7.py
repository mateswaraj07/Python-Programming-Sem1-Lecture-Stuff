"""
Raise and Custom Exceptions
raise lets us create an error ourselves when a condition is not satisfied.
Example:
age = int(input("Enter age: "))
if age < 0:
    raise ValueError("Age cannot be negative")
print("Age:", age)

Write a program that:
1. Takes salary as input.
2. If salary is less than or equal to zero, use raise ValueError("Invalid Salary").
3. Otherwise, display the salary.
4. Handle the exception using except.
"""
try:
    salary=float(input("Enter Salary: "))
    if salary<=0:
        raise ValueError("Invalid Salary")
except ValueError as e:
    print(e)
else:
    print("Salary: ",salary)

