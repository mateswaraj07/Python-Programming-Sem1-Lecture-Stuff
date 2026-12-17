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