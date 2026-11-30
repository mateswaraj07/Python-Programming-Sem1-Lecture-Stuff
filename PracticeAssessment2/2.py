"""Implementation 2
Continue your previous Employee program.

Requirements:
1. Create a method called display().
2. Display Employee ID, Employee Name and Salary.
3. Create two Employee objects with different details.
4. Call display() for both objects."""
class Employee:
    def __init__(self,empid,empname,salary):
        self.empid=empid
        self.empname=empname
        self.salary=salary
    def display(self):
        print(f"\nEmployee ID: {self.empid}\nEmployee Name: {self.empname}\nSalary: {self.salary}\n")
e1=Employee(101,"Swaraj",50000)
e2=Employee(102,"Shreepad",45000)
e1.display()
e2.display()