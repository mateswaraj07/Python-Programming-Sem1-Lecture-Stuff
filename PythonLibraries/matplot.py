import numpy as np
import matplotlib.pyplot as plt
#Student Names
students=np.array(["Charu","Bharat","Swara","Ashish","Rohan"])
#Marks
marks=np.array([
    [78,82,72,86],
    [38,70,72,75],
    [88,92,85,74],
    [35,55,42,63],
    [86,69,76,89]
])

subjects=["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)
#Calculate subject wise average
sub_avg=marks.mean(axis=0)
#Calculate student wise average
stud_avg=marks.mean(axis=1)
print("Subject wise average: ",sub_avg)
print("Student wise average: ",stud_avg)

#1. Line graph-Subjectwise average
plt.plot(
    subjects,sub_avg,color="orange",marker="*",linestyle="-",linewidth=2,markersize=8
)
plt.title("Subject wise Average")
plt.xlabel("Subjects")
plt.ylabel("Average marks")
plt.ylim(0,100)
plt.grid(True)
plt.show()

#2. Bar chart-Student wise average
plt.bar(
    students,
    stud_avg,
    color=["blue","green","orange","purple","cyan"]
)
plt.title("Student wise average marks")
plt.xlabel("Students")
plt.ylabel("Average marks")
plt.ylim(0,100)
plt.grid(axis="y")
plt.show()

#3. Multiple line plots
plt.plot(subjects,marks[0],marker="o",label="Charu")
plt.plot(subjects,marks[1],marker="s",label="Bharat")
plt.plot(subjects,marks[2],marker="^",label="Swara")
plt.plot(subjects,marks[3],marker="d",label="Ashish")
plt.plot(subjects,marks[4],marker="*",label="Rohan")
plt.title("Subject wise Student Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.grid(True)
plt.ylim(0,100)
plt.show()