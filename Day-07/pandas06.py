import pandas as pd
import numpy as np

# Merge two datasets and perform data transformations

df1 = pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["Alex", "Brian", "cindy"],
    "Age": [24, 22, 23]
})

df2 = pd.DataFrame({
    "id": [1, 2, 3],
    "score": [85, 90, 91],
})


print(f"Data Frame 1:\n{df1}")
print("--------------")
print(f"Data Frame 2:\n{df2}")

print("--------------")

merged = pd.merge(df1, df2, how="inner",on="id")
print(f"Merged data:\n{merged}")

print("--------------")
merged["percentage"] = (merged["score"]/200) * 100

print(f"Including percentage:\n{merged}")