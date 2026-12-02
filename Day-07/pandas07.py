import pandas as pd

data = {
    "Name": ["Ravi", "Kiran", "Arjun", "Priya", "Rahul", "Sneha"],
    "Age": [21, 22, None, 24, 23, 25],
    "Salary": [30000, None, None, 45000, None, 50000],
    "Department": ["IT", None, None, None, None, "HR"],
    "Experience": [1, 2, 3, 4, 5, 6],
    "City": [None, None, None, "Hyderabad", None, "Mumbai"],
    "Gender": ["Male", "Male", "Male", "Female", "Male", "Female"]
}

df = pd.DataFrame(data)

df["Salary"] = df["Salary"].fillna(df["Salary"].interpolate())
print(df)

print("----------------")

missing_values = df.isnull().mean() * 100

print(missing_values)

print("----------------")

drop_cols = missing_values[missing_values > 50].index

print(drop_cols)

print("----------------")

df = df.drop(columns=drop_cols)

print(df)