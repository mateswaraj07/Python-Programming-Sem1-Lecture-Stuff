"""Implementation 8
Scenario: Employee Management System
Create two classes.
Class 1: Employee
1. Constructor accepts employee name and salary.
2. Create calculate_bonus().
3. Return 5% of salary.
Class 2: Manager (inherits Employee)
1. Constructor accepts employee name, salary and department.
2. Use super() to call the parent constructor.
3. Override calculate_bonus().
4. Managers receive a 15% bonus.
Create:
- One Employee object.
- One Manager object."""
class Employee:
    def __init__(self,emp_name,sal):
        self.emp_name=emp_name
        self.sal=sal
    def calculate_bonus(self):
        return self.sal*0.05
    def display(self):
        print(f"\nName: {self.emp_name}\nSalary: {self.sal}\nBonus: {self.calculate_bonus()}")
class Manager(Employee):
    def __init__(self, emp_name, sal, dept):
        super().__init__(emp_name, sal)
        self.dept=dept
    def calculate_bonus(self):
        return self.sal*0.15
    def display(self):
        super().display()
        print(f"Department: {self.dept}")
e=Employee("Swaraj",50000)
m=Manager("Pranav",45000,"HR")
e.display()
m.display()