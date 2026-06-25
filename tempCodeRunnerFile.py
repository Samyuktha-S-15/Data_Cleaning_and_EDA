import pandas as pd
df = pd.read_csv("dataset.csv")
print(df.head()) #head() shows the first few rows.
print(df["Item"].value_counts())
