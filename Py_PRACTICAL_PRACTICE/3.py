"""
Inheritance + super() + Method Overriding
These three concepts are closely related, so let's learn them together.
1. What is inheritance?
One class can use the properties and methods of another class.
Think of it like this:
- Parent class → Employee
- Child class → Manager
A Manager is also an Employee, so it can inherit Employee's properties.
2. Syntax
class Parent:
    def display(self):
        print("Parent class")
class Child(Parent):
    pass
c = Child()
c.display()
Output:
Parent class
Notice class Child(Parent).
This means Child inherits Parent.
3. What is super()?
super() allows the child class to call the parent class's methods, especially its constructor.
"""
"""
Create an Employee Payroll System.
1. Create a parent class Employee with name and salary.
2. Create a constructor to initialize both.
3. Create a method display() to print employee details.
4. Create a child class Manager inheriting Employee.
5. Add department in Manager.
6. Use super() to call the parent constructor.
7. Override the display() method to display all three details.
"""
class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def display(self):
        print(f"Name: {self.name}, Salary: {self.salary}")
class Manager(Employee):
    def __init__(self, name, salary,department):
        super().__init__(name, salary)
        self.department=department
    def display(self):
        super().display()
        print("Department: ",self.department)
m=Manager("Swaraj",98000,"IT")
m.display()