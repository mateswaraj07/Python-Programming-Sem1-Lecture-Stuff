# Case Study 3 – Employee Payroll Management
# 20 Marks
#  Slightly Difficult
# This one will test your understanding of all five topics with a few new twists.
# Q1. Class and Constructor (4 Marks)
# 1. Create an Employee class with employee ID, name, basic salary and department.
# 2. Initialize attributes using a constructor.
# 3. Create a method display() to display employee details.
# 4. Create a method calculate_salary() that returns basic salary + bonus.
# Q2. Functions (4 Marks)
# 1. Create total_salary(*args) to calculate the total salary of multiple employees.
# 2. Create employee_info(**kwargs) to display additional employee information.
# Q3. Module (4 Marks)
# Create payroll_utils.py:
# 1. Import the math module.
# 2. Create calculate_tax(salary) that calculates 10% tax.
# 3. Create round_salary(salary) that rounds salary to the nearest integer using math.ceil().
# Q4. Regular Expressions (4 Marks)
# Validate:
# 1. Employee ID: EMP followed by 4 digits.
# 2. Mobile number: exactly 10 digits.
# 3. Email address.
# Q5. Exception Handling (4 Marks)
# 1. Raise ValueError if salary is negative.
# 2. Raise ValueError if employee ID is invalid.
# 3. Handle exceptions using try-except.
import payroll_utils as pu
import re
# Q1. Class and Constructor
class Employee:
    # Initialize attributes
    def __init__(self, id, name, basic_salary, department):
        self.id = id
        self.name = name
        self.basic_salary = basic_salary
        self.department = department
    # Display employee details
    def display(self):
        print(self.id, self.name, self.basic_salary, self.department)
    # Calculate salary with bonus
    def calculate_salary(self, bonus):
        return self.basic_salary + bonus
# Q2. Functions
# Calculate total salary of multiple employees
def total_salary(*args):
    total = sum(args)
    return total
# Display additional employee information
def employee_info(**kwargs):
    print(kwargs)
# Q3. Module
# Calculate tax and round salary
salary = 50000
print("Tax:", pu.calculate_tax(salary))
print("Rounded Salary:", pu.round_salary(salary))
# Q4. Regular Expressions
# 1. Employee ID validation
emp_id = "EMP1234"
if re.fullmatch(r'EMP[0-9]{4}', emp_id):
    print("Valid Employee ID")
else:
    print("Invalid Employee ID")
# 2. Mobile number validation
mobile = "9876543210"
if re.fullmatch(r'[0-9]{10}', mobile):
    print("Valid Mobile Number")
else:
    print("Invalid Mobile Number")
# 3. Email validation
email = "employee@gmail.com"
if re.fullmatch(r'.+@.+\..+', email):
    print("Valid Email")
else:
    print("Invalid Email")
# Q5. Exception Handling
try:
    id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    basic_salary = float(input("Enter Basic Salary: "))
    department = input("Enter Department: ")
    # Validate Employee ID
    if not re.fullmatch(r'EMP[0-9]{4}', id):
        raise ValueError("Invalid Employee ID")
    # Validate Salary
    if basic_salary < 0:
        raise ValueError("Salary cannot be negative")
    # Create object
    e = Employee(id, name, basic_salary, department)
    print("\nEmployee Details:")
    e.display()
    bonus = float(input("Enter Bonus: "))
    print("Total Salary:", e.calculate_salary(bonus))
except ValueError as error:
    print("Error:", error)