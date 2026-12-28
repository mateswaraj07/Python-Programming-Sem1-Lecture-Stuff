"""
Case Study 1: Employee Management System
Create an Employee Management System with these requirements:
1. Create an Employee class with employee ID, name and salary.
2. Use a constructor to initialize the details.
3. Create a method to display employee details.
4. Create a function that accepts multiple employee salaries using *args and returns their average.
5. Raise a ValueError if salary is less than or equal to zero.
6. Handle the exception using try-except.
"""
class Employee:
    def __init__(self,id,name,sal):
        self.id=id
        self.name=name
        self.sal=sal
    def display(self):
        print(self.id," ",self.name," ",self.sal)

def average_sal(*args):
    avg=sum(args)/len(args)
    return avg

try:
    id=int(input("Enter id: "))
    name=input("Enter name: ")
    sal=float(input("Enter Salary: "))
    if sal<=0:
        raise ValueError("Salary Must be Greater than zero")
except ValueError as e:
    print(e)
else:
    e=Employee(id,name,sal)
    e.display()
    print(average_sal(e.sal,10000,20000))