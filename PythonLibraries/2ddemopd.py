import pandas as pd
data={
    "Python":[78,82,72,86],
    "DSA":[38,70,72,75],
    "ADBMS":[88,92,85,74],
    "NTIM":[35,55,42,63]
}
df = pd.DataFrame(data)

#Understand DF properties
print(df.shape)
print(df.columns)
print(df.index)
print(df.size)
print(df.dtypes)

data1={
    "Name":["Swaraj","Shreepad","Harsh","Pravin"],
    "Python":[78,82,72,86],
    "DSA":[38,70,72,75],
    "ADBMS":[88,92,85,74],
    "NTIM":[35,55,42,63]
}
df1 = pd.DataFrame(data1)
print(df1)
#Selecting rows and cols
# 1.Selecting one col
print(df1["Name"])
#2. Multiple cols
print(df1[["Name","Python"]])

#Selectimg rows
print(df1.loc[0])
print(df1.loc[3])

print(df1.loc[1:3])
print(df1.loc[0:2])

print(df1.loc[0,"Python"])