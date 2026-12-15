import pandas as pd
df=pd.read_csv("sales.csv")
print(df)

#Caluclate 
df["Revenue"]=df["Quantity"]*df["Price"]
print(df)

#create price category
df["Price_Category"]=df["Price"].apply(
    lambda x:"Premium" if x>100
        else "Medium" if x>=30
        else "Budget"
)
print(df[["Product","Price","Price_Category"]])