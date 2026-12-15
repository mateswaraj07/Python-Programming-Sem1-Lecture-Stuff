# import pandas as pd
# import pandas as pd
# import os

# path = os.path.join(os.path.dirname(__file__), "sales.csv")

# df = pd.read_csv(path)
# print(df)

# # Reading CSV file
# df = pd.read_csv("sales.csv")
# print(df)
import pandas as pd
import os

# Reading CSV file
path = os.path.join(os.path.dirname(__file__), "sales.csv")

df = pd.read_csv(path)
print(df)


# Continue with your Pandas operations
print("\nFirst 5 records:")
print(df.head())

print("\nLast 5 records:")
print(df.tail())

# --------------------------------------------------
# EXPLORING AND UNDERSTANDING DATASETS
# --------------------------------------------------

# Display first 5 records
print("\nFirst 5 records:")
print(df.head())

# Display last 5 records
print("\nLast 5 records:")
print(df.tail())

# Check number of rows and columns
print("\nNumber of rows and columns:")
print(df.shape)

# Understand column datatypes and non-null values
print("\nDataset information:")
df.info()

# Statistical summary of the dataset
print("\nStatistical summary:")
print(df.describe())

# Display unique categories
print("\nUnique categories:")
print(df["Category"].unique())

# Count the occurrence of each unique category
print("\nCategory counts:")
print(df["Category"].value_counts())


# --------------------------------------------------
# FILTERING AND SORTING
# --------------------------------------------------

# Filter products based on price (below 100)
print("\nProducts below 100:")
exp_product = df[df["Price"] < 100]
print(exp_product)

# Filter based on multiple conditions
# Category = Electronics AND Price > 100
print("\nProducts in Electronics category with price above 100:")
result = df[
    (df["Category"] == "Electronics") &
    (df["Price"] > 100)
]
print(result)

# Sort products by price (highest to lowest)
print("\nData sorted by highest to lowest price:")
sorted_df = df.sort_values(by="Price", ascending=False)
print(sorted_df)

# Sort based on multiple columns
# Category = A to Z and Price = highest to lowest
print("\nData sorted by Category and Price:")
sort_df = df.sort_values(
    by=["Category", "Price"],
    ascending=[True, False]
)
print(sort_df)


# --------------------------------------------------
# HANDLING MISSING VALUES AND DUPLICATE DATA
# --------------------------------------------------

# Creating a sample student dataset
data = {
    "Name": ["rohan", "harshita", "chitra", "rohan", "ameya", "chitra"],
    "Marks": [85, None, 74, 85, 91, None],
    "Attendance": [72, 56, None, 85, 72, None]
}

df = pd.DataFrame(data)

print("\nOriginal student dataset:")
print(df)


# Identify missing values
print("\nMissing values:")
print(df.isnull())

# Count missing values column-wise
print("\nCount of missing values:")
print(df.isnull().sum())

# Remove records containing null values
print("\nDataset after removing null values:")
clean_df = df.dropna()
print(clean_df)

# Fill missing Marks values with mean
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

# Fill missing Attendance values with mean
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())

print("\nDataset after filling missing values:")
print(df)

# Identify duplicate records
print("\nDuplicate records:")
print(df.duplicated())

# Remove duplicate records
df = df.drop_duplicates()

print("\nDataset after removing duplicate records:")
print(df)

# import pandas as pd
# df=pd.read_csv("sales.csv")
# print(df)

# # --exploring and understanding datasets--

# # display first 5 records
# print(df.head())  #head used to display first 5 records

# # displaying last 5 records
# print(df.tail())  #tail used to display last 5 records

# # check number of rows and columns
# print("Number of rows and columns:",df.shape)

# # understand column datatypes and not-null values
# print(df.info())

# # statistical summary of the dataset
# print(df.describe())
# # (for object type of data no summary will be generated)

# # unique category
# print("unique categories:",df["Category"].unique())

# # count the occurance of each unique category
# print(df["Category"].value_counts())

# # --filtering and soring--

# # filtering the products based on price
# exp_prouduct=df[df["Price"]<100]
# print("products above 100:",exp_prouduct)

# # filtering based on multiple conditions
# print("Multiple conditions filter:")
# result=df[(df["Category"]=="Electronics") & (df["Price"]>100)]
# print(result)

# # sort the products by price
# print("Data sorted according to hightest to lowest price:")
# sorted_df=df.sort_values(by="Price",ascending=False)
# print(sorted_df)

# # sort based on multiple columns
# sort_df=df.sort_values(by=["Category","Price"],ascending=[True,False])
# print(sort_df)

# # --handling missing values and duplicate data--

# # calculate total sales
# data={
#     "Name":["rohan","harshita","chitra","rohan","ameya","chitra"],
#     "Marks":[85,None,74,85,91,None],
#     "Attendance":[72,56,None,85,72,None]
# }
# df=pd.DataFrame(data)
# print(df)

# # identify missing values
# print(df.isnull())

# # count missing values column vise
# print(df.isnull().sum())

# # remove records containing null values
# clean_df=df.dropna()
# print(clean_df)

# # fill missing values
# df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
# df["Attendance"]=df["Attendance"].fillna(df["Attendance"].mean())
# print(df)

# # identify duplicate records
# print(df.duplicated())

# # remove duplicate records
# df=df.drop_duplicates()
# print(df)