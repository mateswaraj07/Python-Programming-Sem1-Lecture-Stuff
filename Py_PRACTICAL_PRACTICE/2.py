"""
Getter and Setter Methods
These are related, so we'll learn them together.
Getter: Used to access a private variable.
Setter: Used to modify a private variable.

Q. Create an Employee class with:
1. Private attribute __salary.
2. Constructor to initialize salary.
3. Getter method get_salary().
4. Setter method set_salary().
5. Set salary to 50000 initially, then update it to 60000.
6. Display both values.
"""
class Employee:
    def __init__(self,eid,ename,salary):
        self.eid=eid
        self.ename=ename
        self.__salary=salary
    def get_salary(self):
        return self.__salary
    def set_salary(self,salary):
        if salary<=0:
            print("Salary Should be greater than zero")
        else:
            self.__salary=salary
    def display(self):
        print(f"EmpID; {self.eid}, Name: {self.ename}, Salary: {self.get_salary()}")
e1=Employee(101,"Swaraj",5000)
e1.display()
e1.set_salary(0000)
e1.display()