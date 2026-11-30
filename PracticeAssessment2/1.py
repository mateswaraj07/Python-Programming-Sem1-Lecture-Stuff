"""Create a class called Employee.
Requirements:
1. Create an Employee class.
2. Create a constructor.
3. Accept the following parameters:
   - Employee ID
   - Employee Name
   - Salary
4. Store all three values using self."""
class Employee:
    def __init__(self,empid,empname,salary):
        self.empid=empid
        self.empname=empname
        self.salary=salary