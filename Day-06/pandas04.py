import pandas as pd

df = pd.read_csv("CSV_File/color_x11.csv")

print("------------------------")

print(df.head())

print("------------------------")

print(df.tail(4))

print("------------------------")

print(df.info())

print("------------------------")

print(df.describe())

print("------------------------")

print(df["Name"])

print("------------------------")

print(df[["Name", "HEX"]])

print("------------------------")

print(df[df["Name"].str.startswith("A")])

print("------------------------")

print(df.iloc[0])

print("------------------------")

print(df.iloc[:, 0])

print("------------------------")

print(df.loc[0])

print("------------------------")

print(df.loc[:, "HEX"])

print("------------------------")