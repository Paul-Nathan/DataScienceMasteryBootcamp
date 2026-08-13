import pandas as pd
import numpy as np

#Create simple dataset
data = {
    "Name": ["Alice", "Bob", np.nan, "David"],
    "Age":[24, np.nan, 30, 35],
    "Score": [85, 90, np.nan, 88],
}

#Converting data dictionary to dataframe
df = pd.DataFrame(data)
print("Original Dataset: \n", df)

#Filling and Interpolation of missing values
df["Age"] = df["Age"].fillna(df["Age"].mean()) #Filling the missing age values with the mean of the age column
df["Score"] = df["Score"].interpolate() #Interpolating the score missing values of the score column

#Renaming the columns
df = df.rename(columns={"Name":"Student_name", "Score": "Exam Score"})
print("Dataset: \n", df)



