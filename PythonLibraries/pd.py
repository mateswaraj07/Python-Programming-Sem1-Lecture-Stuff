import pandas as pd
df=pd.read_csv("sales.csv")
print(df)

# --exploring and understanding datasets--

# display first 5 records
print(df.head())  #head used to display first 5 records

# displaying last 5 records
print(df.tail())  #tail used to display last 5 records

# check number of rows and columns
print("Number of rows and columns:",df.shape)

# understand column datatypes and not-null values
print(df.info())

# statistical summary of the dataset
print(df.describe())
# (for object type of data no summary will be generated)

# unique category
print("unique categories:",df["Category"].unique())

# count the occurance of each unique category
print(df["Category"].value_counts())

# --filtering and soring--

# filtering the products based on price
exp_prouduct=df[df["Price"]<100]
print("products above 100:",exp_prouduct)

# filtering based on multiple conditions
print("Multiple conditions filter:")
result=df[(df["Category"]=="Electronics") & (df["Price"]>100)]
print(result)

# sort the products by price
print("Data sorted according to hightest to lowest price:")
sorted_df=df.sort_values(by="Price",ascending=False)
print(sorted_df)

# sort based on multiple columns
sort_df=df.sort_values(by=["Category","Price"],ascending=[True,False])
print(sort_df)

# --handling missing values and duplicate data--

# calculate total sales
data={
    "Name":["rohan","harshita","chitra","rohan","ameya","chitra"],
    "Marks":[85,None,74,85,91,None],
    "Attendance":[72,56,None,85,72,None]
}
df=pd.DataFrame(data)
print(df)

# identify missing values
print(df.isnull())

# count missing values column vise
print(df.isnull().sum())

# remove records containing null values
clean_df=df.dropna()
print(clean_df)

# fill missing values
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df["Attendance"]=df["Attendance"].fillna(df["Attendance"].mean())
print(df)

# identify duplicate records
print(df.duplicated())

# remove duplicate records
df=df.drop_duplicates()
print(df)