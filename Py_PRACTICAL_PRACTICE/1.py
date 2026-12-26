"""OOP – Class, Object, Constructor and Methods"""
"""
Create a Student class with:
- roll_no
- name
- marks
Requirements:
1. Use a constructor to initialize all three attributes.
2. Create a method called display() to print the details.
3. Create two student objects.
4. Call the display method for both objects.
"""
class Student:
    def __init__(self,rollno,name,marks):
        self.rollno=rollno
        self.name=name
        self.marks=marks
    def display(self):
        print(
            f"Rollno: {self.rollno}\nName: {self.name}\nMarks: {self.marks}"
        )
s1=Student(2601120,"Swaraj Mate",100)
s2=Student(2601126,"Pravin Nangare", 90)
s1.display()
s2.display()

"""Remember:
- Class = Blueprint
- Object = Instance of a class
- Constructor = Initializes object attributes
- self = Refers to the current object
- Method = Function inside a class"""