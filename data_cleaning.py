#load the datset
import numpy as np 
import pandas as pd
df = pd.read_csv("dataset.csv")
print(df.head()) #head() shows the first few rows.

#understand the dataset 
print(df.shape)
df.info() #Shows column names, data types, missing values
print(df.describe()) #shows mean, min, max, standard deviation
#to check missing values: 
df.isnull().sum()

for column in df.columns:
    print(column)
    print(df[column].value_counts())
    print("---------------------------")
#convert wrong values into missing values 
df.replace(["ERROR","UNKNOWN","None"], np.nan, inplace=True)

df["Quantity"] = pd.to_numeric(df["Quantity"])
df["Price Per Unit"] = pd.to_numeric(df["Price Per Unit"])
df["Total Spent"] = pd.to_numeric(df["Total Spent"])

print(df.info())

# Fill numerical columns
for column in df.select_dtypes(include="number"):
    df[column]=df[column].fillna(df[column].mean())

# Fill categorical columns
for column in df.select_dtypes(include="string"):
    df[column]=df[column].fillna(df[column].mode()[0])

# Remove duplicates
df.drop_duplicates(inplace=True)

print(df.isnull().sum())
df.to_csv("cleaned_dataset.csv",index=False)