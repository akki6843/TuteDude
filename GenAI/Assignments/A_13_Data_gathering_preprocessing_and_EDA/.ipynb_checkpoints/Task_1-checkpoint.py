"""
Task 1: Data load from CSV 
1: Download any dataset from Kaggle in CSV format. 
2: Loaded using pandas.  
3: Print the following. 
    Shape of the data 
    Column names
    First five rows 
    Other pre-processing techniques discussed in this lecture 

"""

import errno

import pandas as pd
df = pd.read_csv("GenAI\\Assignments\\A_13_Data_gathering_preprocessing_and_EDA\\data\\Brazilian_Ecommerce.csv", error_bad_lines=False, warn_bad_lines=True)

print("Shape of the data:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst five rows:")
print(df.head())

print("\nOther pre-processing techniques discussed in this lecture:")
print("- Handling missing values")
print(df.isna().sum())
print("- Data type conversion")
print(df.dtypes)
print("- Feature selection")
print(df.describe())