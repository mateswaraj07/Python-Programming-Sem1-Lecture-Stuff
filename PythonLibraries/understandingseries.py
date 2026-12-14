import pandas as pd
marks = pd.Series([78,82,72,86])
print(marks)


#Creating Series with custom Indexes
marks = pd.Series([78,82,72,86],index=["Swaraj","Shreepad","Harsh","Pravin"])
print(marks)

#Accessing Series elements
print(marks["Swaraj"])
print(marks["Pravin"])

#Series Operations
print(marks.mean())
print(marks.max())
print(marks.min())
print(marks.sum())