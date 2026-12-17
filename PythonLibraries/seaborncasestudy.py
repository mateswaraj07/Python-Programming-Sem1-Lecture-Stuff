"""Case Study 1:Problem Statement Using the Tips dataset: 
1. Extract total_bill and tip as Numpy arrays (2m) 
2. Detect Missing values in tip and total_bill. (5m) 
3. Fill missing tip with the median. (5m) 
4. Rank customers by tip percentage. (5m) 
5. Scatter plot: total bill vs tip. (8m)"""
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
#load tips dataset
tips=sns.load_dataset('tips')
#print(tips)
#1. Extract total_bill and tip as NumPy arrays. (2 M)
total_bill_np = tips['total_bill'].to_numpy()
tip_np = tips['tip'].to_numpy()
print("NumPy Array - total_bill;\n", total_bill_np[:10])
print("NumPy Array - tip: \n", tip_np[:10])
# 2. Detect missing values in tip and total_bill. (5 M) 
missing_total_bill = tips['total_bill'].isna().sum() 
missing_tip = tips['tip'].isna().sum()
print("\nMissing total_bill values:", missing_total_bill)
print("Missing tip values:", missing_tip)
#3. Fill missing tip with the median. (5m) 
median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)
print("\nMedian tip: ",median_tip)
print("Missing tip values after filling: ",tips['tip'].isna().sum())
#4. Rank customers by tip percentage. 
tips['tip_percent']=(tips['tip']/tips['total_bill']*100)
tips['tip_rank']=tips['tip_percent'].rank(ascending=False)
print("\nTop 5 ranked customers by tip percentage:")
print(tips[['total_bill','tip','tip_percent','tip_rank']].head())
#5. Scatter plot: total bill vs tip. (8m)
plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'],tips['tip'])
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip ($)')
plt.title('Scatter Plot: Total Bill vs Tip')
plt.grid(True)
plt.show()

"""Case Study 2: Problem Statement Using the car_crashes dataset:
Create a NumPy array of total crashes from the dataset. (2 M)
Create a Series for alcohol-related crashes (alcohol). (5 M)
Check for missing values and fill missing entries in not_distracted using the column mean. (5 M)
Select all rows where speeding rate is greater than median. (5 M)
Plot a scatter plot of alcohol vs speeding. (8 M)"""
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
# Load dataset
df = sns.load_dataset('car_crashes')
# Q1: NumPy array of total crashes
crashes = np.array(df['total'])
print("Total Crashes:")
print(crashes)
# Q2: Series of alcohol-related crashes
alcohol_series = pd.Series(df['alcohol'])
print("Alcohol Series:")
print(alcohol_series)
# Q3: Check and fill missing values
print("Missing values before:")
print(df['not_distracted'].isnull().sum())
mean_value = df['not_distracted'].mean()
df['not_distracted'] = df['not_distracted'].fillna(mean_value)
print("Missing values after:")
print(df['not_distracted'].isnull().sum())
# Q4: Rows where speeding > median
median_value = df['speeding'].median()
result = df[df['speeding'] > median_value]
print("Rows with speeding greater than median:")
print(result)
# Q5: Scatter plot
plt.scatter(df['alcohol'], df['speeding'])
plt.xlabel('Alcohol')
plt.ylabel('Speeding')
plt.title('Alcohol vs Speeding')
plt.show()
