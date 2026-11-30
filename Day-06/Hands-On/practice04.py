import os

import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv")

filtered_date = df[(df["species"] == "setosa") & (df["sepal_length"] > 4.9)]

print(filtered_date.shape)

print(filtered_date.head())

filtered_date.to_csv("../CSV_File/setosa_sample.csv", index=False)