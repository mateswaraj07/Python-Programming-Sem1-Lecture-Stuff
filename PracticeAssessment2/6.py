"""Implementation 6
Scenario: Online Examination System
Create a class called Exam.
Requirements:
1. Constructor should accept student name and marks.
2. Create a method validate_marks().
3. Marks must be between 0 and 100.
4. If marks are invalid, raise a ValueError.
5. Handle the exception using try and except.
6. Use finally to display "Exam validation completed".
Create two objects:
- Student 1: Rahul, 85 marks.
- Student 2: Priya, 120 marks."""
# class InvalidMarksError(Exception):
#     pass
class Exam:
    def __init__(self,student_name,marks):
        self.student_name=student_name
        self.marks=marks
    def validate_marks(self):
        try:
            if self.marks<0 or self.marks>100:
                #raise InvalidMarksError("Marks must be between 0 and 100")
                raise ValueError("Marks must be between 0 and 100")
            print("Valid Marks: ",self.marks)
        # except InvalidMarksError as e:
        #     print("Error: ",e)
        except ValueError as e:
            print("Error: ",e)
        finally:
            print("Exam Validation Completed")
e1=Exam("Rahul",85)
e2=Exam("Priya",120)
e1.validate_marks()
e2.validate_marks()