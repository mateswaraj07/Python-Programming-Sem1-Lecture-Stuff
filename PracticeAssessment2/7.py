"""Implementation 7
Scenario: College Admission Management System
Create a Student class.
Requirements:
1. Constructor accepts student name.
2. Generate a random admission number between 1000 and 9999 using random.
3. Store the current admission date using datetime.
4. Create a display() method to display student details.
5. Create a class variable college_name = "MES IMCC".
6. Create a class method change_college() to update the college name.
Create two Student objects and demonstrate changing the college name."""
import random as r
import datetime as d
class Student:
    college_name="MES IMCC"
    def __init__(self,sname):
        self.sname=sname
        self.admission_no=r.randint(1000,9999)
        self.admission_date=d.datetime.now()
    def display(self):
        print(f"\nStudent Name: {self.sname}\nAdmission No: {self.admission_no}\nAdmission Date: {self.admission_date.strftime("%d-%m-%Y")}\nCollege Name: {self.college_name}")
    @classmethod
    def change_college(cls,cname):
        cls.college_name=cname
s1=Student("Swaraj")
s2=Student("Pranav")
s1.display()
s2.display()
Student.change_college("MES Institue of Management and Career Courses (IMCC)")
s1.display()
s2.display()