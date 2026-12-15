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

#Caluclate discount and dicounted price
#10% dicount on all products
df["Discount"]=df["Price"]*0.10
df["Discount_price"]=df["Price"]-df["Dicount"]
print(df["Product","Price","Dicount","Discount_price"])

disc_rates={
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    "Stationary":0.08
}
df["Dicount_Rate"]=df["Category"].map(disc_rates)
df["Final_Price"]=(df["Price"]*(1-df["Dicount_Rate"]))
print(df[[
    "Product",
    "Category",
    "Price",
    "Discount_Rate",
    "Final_Price"
]])


#Grouping and Aggregation
#Caluclate revenue category wise
category_sales=df.groupby("Category")["Revenue"].sum()
print(category_sales)

#Calcualte total quantity sold category
category_qty=df.groupby("Category"["Quantity"]).sum()
print(category_qty)