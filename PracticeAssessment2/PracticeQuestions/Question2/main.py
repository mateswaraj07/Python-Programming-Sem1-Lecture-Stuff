import datetime as dt
from grade import calculate_grade
import threading
import time
#Q1
class Student:
    def __init__(self,rollno,name,marks):
        self.rollno=rollno
        self.name=name
        self.__marks=marks
        self.admission_date=dt.datetime.now() #Q7
    def display(self):
        print(f"\nRollno: {self.rollno}\nName: {self.name}\nAdmission Date: {self.admission_date.strftime("%d-%m-%Y")}\nMarks: {self.__marks}\nGrade: {self.calculate_grade()}")
    #Q3
    def get_marks(self):
        return self.__marks
    def set_marks(self,marks):
        if marks<0 or marks>100:
            #print("Invalid Marks!")
            raise ValueError("Invalid Marks!")
        else:
            self.__marks=marks
    #Q4
    def calculate_grade(self):
        # if self.__marks>90:
        #     grade='A'
        # elif self.__marks>75:
        #     grade='B'
        # elif self.__marks>60:
        #     grade='C'
        # elif self.__marks>40:
        #     grade='D'
        # else:
        #     grade='F'
        # return grade
        return calculate_grade(self.__marks)
#Q9
class MeritStudent(Student):
    def __init__(self, rollno, name, marks):
        super().__init__(rollno, name, marks)
    def calculate_grade(self):
        return 'A+'
#Q5
class Department:
    def __init__(self):
        self.students=[]
    def add_student(self,student):
        self.students.append(student)
    def display_student(self):
        for s in self.students:
            s.display()

#Q2
s1=Student(2601120,"Swaraj",90)
s2=Student(2601121,"Pranav",75)
s3=MeritStudent(2601187,"Shreepad",99)

d=Department()
s1.display()
s2.display()

print(s1.name," ",s1.get_marks())
print(s2.name," ",s2.get_marks())
#Q6
try:
    s1.set_marks(95)
    s2.set_marks(120)
except ValueError as e:
    print("Error: ",e)
s1.display()
s2.display()

d.add_student(s1)
d.add_student(s2)
d.display_student()

s3.display()

#Q10
def report_generation():
    print("Report Generation Started...")
    time.sleep(3)
    print("Report Generated...")
t1=threading.Thread(target=report_generation)
t1.start()
t1.join()