"""
Static Method and Class Method
These two are related, so let's learn them together.
1. Static Method
A static method is a method that does not need self or cls.
We use @staticmethod.
class Employee:
    @staticmethod
    def greet():
        print("Welcome to Employee System")
Employee.greet()
2. Class Method
A class method works with the class itself rather than a particular object.
We use @classmethod and cls.
class Employee:
    count = 0
    def __init__(self, name):
        self.name = name
        Employee.count += 1
    @classmethod
    def total_employees(cls):
        print("Total Employees:", cls.count)
e1 = Employee("Swaraj")
e2 = Employee("Rahul")
Employee.total_employees()
Output:
Total Employees: 2
Remember this table
Feature	                Static Method	                    Class Method
Decorator	            @staticmethod	                    @classmethod
First parameter	        None required	                    cls
Works with	            General related functionality	    Class variables
Access class directly?	Not automatically	                Yes, through cls
"""
"""
Create an Employee class.
1. Create a class variable count = 0.
2. Constructor should accept employee name.
3. Increment count whenever an object is created.
4. Create a class method total_employees() to display total employees.
5. Create a static method company_info() to display "Welcome to ABC Company".
6. Create three employee objects.
7. Call both methods.
"""
class Employee:
    count=0
    def __init__(self,ename):
        self.ename=ename
        Employee.count+=1
    @classmethod
    def total_employees(cls):
        print("Total Employees: ",cls.count)
    @staticmethod
    def company_info():
        print("Welcome to ABC Company")
Employee.company_info()
e1=Employee("Swaraj")
Employee.total_employees()
e2=Employee("Pravin")
Employee.total_employees()
e3=Employee("Harsh")
Employee.total_employees()