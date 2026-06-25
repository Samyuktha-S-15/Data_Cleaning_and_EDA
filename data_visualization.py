#Exploratory Data Analysis(EDA)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("cleaned_dataset.csv")

# Basic insights using NumPy
print("Total transactions:", len(df))

print("Average spending:")
print(np.mean(df["Total Spent"]))

print("Maximum spending:")
print(np.max(df["Total Spent"]))

print("Minimum spending:")
print(np.min(df["Total Spent"]))

print("Total revenue:")
print(np.sum(df["Total Spent"]))

# Most sold item
print("Most popular item:")
print(df["Item"].mode()[0])

# Payment method analysis
print(df["Payment Method"].value_counts())

#visualization

#Which item is ordered most?(item popularity- bar chart)
df["Item"].value_counts().plot(kind="bar")
plt.title("Most Sold Items")
plt.xlabel("Item")
plt.ylabel("Number of Orders")
plt.show()

#Payment method distribution (Pie chart)
df["Payment Method"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Distribution")
plt.ylabel("")
plt.show()

#Spending distribution (Histogram) -  
plt.hist(df["Total Spent"])
plt.title("Customer Spending Distribution")
plt.xlabel("Total Spent")
plt.ylabel("Frequency")
plt.show()

#Price vs Total Spending (Scatter plot)
plt.scatter(
    df["Price Per Unit"],
    df["Total Spent"]
)
plt.xlabel("Price Per Unit")
plt.ylabel("Total Spent")
plt.title("Price vs Total Spending")
plt.show()

#Correlation calculation using NumPy 
""" 
1 → strong positive relationship
0 → no relationship
-1 → negative relationship
"""

correlation = np.corrcoef(
    df["Quantity"],
    df["Total Spent"]
)
print(correlation)
