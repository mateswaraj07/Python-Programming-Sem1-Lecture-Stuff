####Student Performance Analysis####
import numpy as np
students=np.array(["Sneha","Minakshi","Darshana","Dev","Harshit"])
print(students)
marks=np.array([
[15,43,44,75,72],
[12,34,56,78,90],
[11,22,33,44,55],
[10,20,30,40,50],
[15,43,44,75,72]
])
#print(marks)
#Student-wise average marks
stud_avg=marks.mean(axis=1)
print("Student-wise average marks:")
print(stud_avg)
#Subject-wise average marks
sub_avg=marks.mean(axis=0)
print("Subject-wise average marks:")
print(sub_avg)
#Number of failed students
failed=(marks<40).sum(axis=1)
print("Number of failed students:")
print(failed)
#Students needs support
sup=students[stud_avg<50]
print("Students needs support:")
print(sup)
#Highest marks in each subject
highest_marks=marks.max(axis=0)
print("Highest marks in each subject:")
print(highest_marks)    
#Lowest marks in each subject
lowest_marks=marks.min(axis=0)
print("Lowest marks in each subject:")
print(lowest_marks)
#Find total marks obtained by each student
total_marks=marks.sum(axis=1)
print("Total marks obtained by each student:")
print(total_marks)

#Display student and their total marks
for i in range(len(students)):
    print(f"{students[i]}: {total_marks[i]}")

#Identify students scoring above 75% average marks
above_75=students[stud_avg>75]
print("Students scoring above 75% average marks:")
print(above_75)
#or
students_avg=marks.mean(axis=1)
print("Student averages: ", students_avg)
top_students=students[students_avg>75]
print("Top students: ", top_students)

#Add grace marks without allowing any student to exceed 100 marks
grace_marks=5
marks=np.minimum(marks + grace_marks, 100)
print("Marks after adding grace marks:")
print(marks)