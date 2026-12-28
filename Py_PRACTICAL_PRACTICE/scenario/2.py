"""
Case Study 1: Student Registration and Management System
Practice – 20 Marks
 All 5 Topics
Problem Statement:
Create a Student Registration System with the following requirements.
Q1. Class and Constructor (4 Marks)"""
import student_utils as su
import re
#1. Create a Student class with student ID, name, email and marks.
class Student:
    # 2. Use a constructor to initialize all attributes.
    def __init__(self,id,name,email,marks):
        self.id=id
        self.name=name
        self.email=email
        self.marks=marks
    # 3. Create a display() method to display student details.
    def display(self):
        print(self.id," ",self.name," ",self.email," ",self.marks,)
# Q2. Functions (4 Marks)
# 1. Create a function calculate_average(*args) that accepts multiple subject marks.
def calculate_average(*args):
    avg=sum(args)/len(args)
    # 2. Return the average of all marks.
    return avg
# 3. Create another function using **kwargs to display student additional details.
def details(**kwargs):
    print(kwargs)
    # Q3. Module (4 Marks)
    # 1. Create a module named student_utils.py.
    # 2. Define a function grade(marks) inside it.
    # 3. Return grades according to the following conditions:
    # Marks	Grade
    # 75 and above	A
    # 60–74	B
    # 40–59	C
    # Below 40	Fail
try:
    s=Student("MCA2120","Swaraj","mateswarj07@gmail.com",89)
    if s.marks<0 or s.marks>100:
        raise ValueError("Marks must be >0")
except ValueError as e:
    print(e)
else:
    s.display()
    print("Grade: ",su.grade(s.marks))
    # Q4. Regular Expressions (4 Marks)
    # Use the re module to validate:
    # 1. Email address.
    email=s.email
    pattern=r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
    if re.fullmatch(pattern,email):
        print("Valid Email")
    else:
        print("Invalid Email")
    # 2. Mobile number (10 digits).
    mobile="8907654321"
    if re.fullmatch(r'[0-9]{10}', mobile):
        print("Valid Mobile Number")
    else:
        print("Invalid Mobile Number")
    # 3. Student ID (format: MCA followed by 4 digits).
    studid=s.id
    if re.fullmatch(r'MCA[0-9]{4}', studid):
        print("Valid Student ID")
    else:
        print("Invalid Student ID")
    # Q5. Exception Handling (4 Marks)
    # 1. Raise ValueError if marks are less than 0 or greater than 100.
    # 2. Handle invalid input using try-except.
    # 3. Display an appropriate error message.