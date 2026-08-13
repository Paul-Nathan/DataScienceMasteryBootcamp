import pandas as pd

df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
})

df2 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Score": [85, 90, 88]
})

print("Dataset 1: \n", df1)
print("Dataset 2: \n", df2)

#Merging the 2 dataframes on ID with Inner join
merged = pd.merge(df1, df2, how="inner", on="ID")
print("Merged Dataset: \n", merged)

#Creating  new column "score_percentage"
merged["Score_percentage"] = (merged["Score"] * 100) / 100
print("Final dataset: \n", merged)

