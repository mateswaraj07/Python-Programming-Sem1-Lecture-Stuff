import pandas as pd
import os

# Reading CSV file
path = os.path.join(os.path.dirname(__file__), "sales.csv")

df = pd.read_csv(path)
print(df)


# --------------------------------------------------
# DISPLAY FIRST AND LAST RECORDS
# --------------------------------------------------

print("\nFirst 5 records:")
print(df.head())

print("\nLast 5 records:")
print(df.tail())


# --------------------------------------------------
# DATA TRANSFORMATION
# --------------------------------------------------

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Price"]
print("\nRevenue:")
print(df)


# Create Price Category
df["Price_Category"] = df["Price"].apply(
    lambda x: "Premium" if x > 100
    else "Medium" if x >= 30
    else "Budget"
)

print("\nPrice Category:")
print(df[["Product", "Price", "Price_Category"]])


# --------------------------------------------------
# CALCULATE DISCOUNT AND DISCOUNTED PRICE
# --------------------------------------------------

# 10% discount on all products
df["Discount"] = df["Price"] * 0.10

df["Discount_Price"] = df["Price"] - df["Discount"]

print("\nDiscounted Price:")
print(df[["Product", "Price", "Discount", "Discount_Price"]])


# Category-wise discount rates
disc_rates = {
    "Electronics": 0.10,
    "Furniture": 0.15,
    "Office Supplies": 0.15,
    "Stationery": 0.08
}

# Apply discount rate according to category
df["Discount_Rate"] = df["Category"].map(disc_rates)

# Calculate final price after discount
df["Final_Price"] = df["Price"] * (1 - df["Discount_Rate"])

print("\nFinal Price:")
print(df[
    [
        "Product",
        "Category",
        "Price",
        "Discount_Rate",
        "Final_Price"
    ]
])


# --------------------------------------------------
# GROUPING AND AGGREGATION
# --------------------------------------------------

# Calculate revenue category-wise
category_sales = df.groupby("Category")["Revenue"].sum()

print("\nCategory-wise Sales:")
print(category_sales)


# Calculate total quantity sold category-wise
category_qty = df.groupby("Category")["Quantity"].sum()

print("\nCategory-wise Quantity:")
print(category_qty)


# Calculate multiple aggregate values
category_report = df.groupby("Category").agg(
    Total_ord=("OrderID", "count"),
    Total_qty=("Quantity", "sum"),
    Total_rev=("Revenue", "sum"),
    Avg_ord_revenue=("Revenue", "mean"),
    Avg_Unit_price=("Price", "mean")
)

print("\nCategory-wise Report:")
print(category_report)


# --------------------------------------------------
# OVERALL SUMMARY
# --------------------------------------------------

print("\nOverall Summary:")

print("Total Revenue:", df["Revenue"].sum())

print("Total Quantity Sold:", df["Quantity"].sum())

print("Average Revenue per Order:", df["Revenue"].mean())

print("Highest Order Revenue:", df["Revenue"].max())

print("Lowest Order Revenue:", df["Revenue"].min())

print("Total Orders:", df["OrderID"].count())


# --------------------------------------------------
# CONCATENATING DATASETS
# --------------------------------------------------

# Creating Group 1
group1 = pd.DataFrame({
    "Name": ["Akshay", "Reva"],
    "Marks": [67, 80]
})

# Creating Group 2
group2 = pd.DataFrame({
    "Name": ["Charu", "Dev"],
    "Marks": [89, 20]
})

# Combining both datasets
combined = pd.concat([group1, group2], ignore_index=True)

print("\nCombined Dataset:")
print(combined)

# Merging two DataFrames

students = pd.DataFrame({
    "Rno": [101, 102, 103, 104],
    "Name": ["Ashish", "Charu", "Dev", "Rohan"]
})

marks = pd.DataFrame({
    "Rno": [101, 102, 103, 104],
    "Python": [78, 82, 72, 86],
    "DSA": [38, 70, 72, 75],
    "ADBMS": [88, 92, 85, 74],
    "NTIM": [35, 55, 42, 63]
})

# Merge both DataFrames using Rno
result = pd.merge(students, marks, on="Rno")

print(result)

#Inner Join
r1=pd.merge(students,marks,on="Rno",how="inner")
print(r1)
#Left Join
r2=pd.merge(students,marks,on="Rno",how="left")
print(r2)
#Outer Join
r3=pd.merge(students,marks,on="Rno",how="outer")
print(r3)
#Right Join
r4=pd.merge(students,marks,on="Rno",how="right")
print(r4)


import pandas as pd

# --------------------------------------------------
# DATE AND TIME DATA
# --------------------------------------------------

# Create a DataFrame with date and time
sensor_data = pd.DataFrame({
    "Date": [
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00"
    ],
    "Temperature": [25, 30, 31, 29, 31],
    "Humidity": [65, 60, 58, 63, 31]
})

# Convert Date column into datetime format
sensor_data["Date"] = pd.to_datetime(sensor_data["Date"])

print("\nOriginal Sensor Data:")
print(sensor_data)


# --------------------------------------------------
# EXTRACT DATE COMPONENTS
# --------------------------------------------------

# Extract day
sensor_data["Day"] = sensor_data["Date"].dt.day

# Extract hour
sensor_data["Hour"] = sensor_data["Date"].dt.hour

# Extract month
sensor_data["Month"] = sensor_data["Date"].dt.month

# Extract year
sensor_data["Year"] = sensor_data["Date"].dt.year

print("\nDate Components:")
print(sensor_data)


# --------------------------------------------------
# DAILY AVERAGE TEMPERATURE
# --------------------------------------------------

# Extract date only (remove time)
sensor_data["Dateonly"] = sensor_data["Date"].dt.date

# Calculate daily average temperature
daily_avg = sensor_data.groupby("Dateonly")["Temperature"].mean()

print("\nDaily Average Temperature:")
print(daily_avg)

# #DATE AND TIME DATA
# #Create a date column
# sensor_data=pd.DataFrame({
#     "Date":[
#         "2026-12-01 09:00",
#         "2026-12-01 10:00",
#         "2026-12-01 11:00",
#         "2026-12-02 09:00",
#         "2026-12-02 10:00"
#     ],
#     "temperature":[25,30,31,29,31],
#     "Humidity":[65,60,58,63,31]
# })
# sensor_data["Date"]=pd.to_datetime(sensor_data["Date"])
# print(sensor_data)

# #Extract date components
# sensor_data["Day"]=sensor_data["Date"].dt.day
# sensor_data["Hour"]=sensor_data["Date"].dt.hour
# sensor_data["Month"]=sensor_data["Date"].dt.month
# sensor_data["Year"]=sensor_data["Date"].dt.year
# print(sensor_data)

# #Daily Average Temperature
# sensor_data["Dateonly"]=sensor_data["Date"].dt.date
# daily_avg=sensor_data.groupby("Dateonly")["Temperature"].mean()
# print(daily_avg)

# # import pandas as pd
# import pandas as pd
# import os

# # Reading CSV file
# path = os.path.join(os.path.dirname(__file__), "sales.csv")

# df = pd.read_csv(path)
# print(df)


# # Continue with your Pandas operations
# print("\nFirst 5 records:")
# print(df.head())

# print("\nLast 5 records:")
# print(df.tail())

# #Caluclate 
# df["Revenue"]=df["Quantity"]*df["Price"]
# print(df)

# #create price category
# df["Price_Category"]=df["Price"].apply(
#     lambda x:"Premium" if x>100
#         else "Medium" if x>=30
#         else "Budget"
# )
# print(df[["Product","Price","Price_Category"]])

# #Caluclate discount and dicounted price
# #10% dicount on all products
# df["Discount"]=df["Price"]*0.10
# df["Discount_price"]=df["Price"]-df["Dicount"]
# print(df["Product","Price","Dicount","Discount_price"])

# disc_rates={
#     "Electronics":0.10,
#     "Furniture":0.15,
#     "Office Supplies":0.15,
#     "Stationary":0.08
# }
# df["Dicount_Rate"]=df["Category"].map(disc_rates)
# df["Final_Price"]=(df["Price"]*(1-df["Dicount_Rate"]))
# print(df[[
#     "Product",
#     "Category",
#     "Price",
#     "Discount_Rate",
#     "Final_Price"
# ]])


# #Grouping and Aggregation
# #Caluclate revenue category wise
# category_sales=df.groupby("Category")["Revenue"].sum()
# print(category_sales)

# #Calcualte total quantity sold category
# category_qty=df.groupby("Category"["Quantity"]).sum()
# print(category_qty)


# #Calculate multiple aggregate values
# category_report=df.groupby("Category").agg(
#     Total_ord=("OrderID","count"),
#     Total_qty=("Quantity","sum"),
#     Total_rev=("Revenue","sum"),
#     Avg_ord_revenue=("Revenue","mean"),
#     Avg_Unit_price=("Price","mean")
# )
# print(category_report)

# #Overall Summary
# print("Total Revenue: ",df["Revenue"].sum())
# print("Total Quantity sold: ",df["Quantity"].sum())
# print("Average revenue per order: ",df["Revenue"].mean())
# print("Highest order revenue: ",df["Revenue"].max())
# print("Lowest order revenue: ",df["Revenue"].min())
# print("Total orders: ",df["OrderID"].count())

# #Concatenating datasets
# group1=pd.DataFrame({"Name":["Akshay","Reva"]},
#                     {"Marks":[67,80]})
# group2=pd.DataFrame({"Name":["Charu","Dev"]},
#                     {"Marks":[89,20]})
# combined=pd.concat(group1,group2)