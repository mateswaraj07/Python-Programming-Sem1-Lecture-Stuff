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