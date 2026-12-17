import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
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


#Scatter Plot - Student Performance
plt.scatter(
    sub_avg,
    sub_avg[:4],
    color="orange",
    s=100
)
plt.title("Scatter plot demonstration")
plt.xlabel("Subject Average")
plt.ylabel("Student Average")
plt.grid(True)
plt.show()

#Scatter Plot 2
study_hrs=np.array([1,2,3,4,5,6,7])
stud_marks=np.array([40,78,56,85,60,96,74])
plt.scatter(study_hrs,stud_marks,color="green")
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

#2B. Horizontal Bar chart-Student wise average
plt.barh(
    students,
    stud_avg,
    color=["blue","green","orange","purple","cyan"]
)
plt.title("Student wise average marks")
plt.xlabel("Students")
plt.ylabel("Average marks")
plt.xlim(0,100)
plt.show()

#Histogram
all_marks=marks.flatten()
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)
plt.title("Distribution of marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

df=pd.read_csv("sales.csv")
#print(df.head())
#Create revenue column
df["Revenue"]=df["Quantity"]*df["Price"]
print(df)

#Bar chart - category wise revenue
cat_revenue=df.groupby("Category")["Revenue"].sum()
print(cat_revenue)
#Visualization
cat_revenue.plot(
    kind="bar",
    color="cyan",
    edgecolor="red"
)
plt.title("Category wise revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.show()

#Pie Chart - Category wise quantity sold
cat_qty=df.groupby("Category")["Quantity"].sum()
plt.pie(
    cat_qty,
    labels=cat_qty.index,
    autopct="%1.11f%%",
    startangle=90
)
plt.title("Category wise quantity sold")
plt.show()

#Histogram-product price distribution
plt.hist(
    df["Price"],
    bins=6,
    color="orange",
    edgecolor="green"
)
plt.title("Distribution of Product Price")
plt.xlabel("Product Price")
plt.ylabel("No.of Products")
plt.show()

#Scatter Plot- Quantity vs  Revenue
plt.scatter(
    df["Quantity"],
    df["Revenue"],
    color="violet",
    s=80
)
plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

#Line plot- Revenue by order
plt.plot(
    df["OrderID"],
    df["Revenue"],
    color="orange",
    marker="*"
)
plt.title("Revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(False)
plt.show()