import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv")

print(f"First five rows \n{df.head()}")
print(f"Last five rows \n{df.tail()}")

print(df.info())

print(df.describe())
