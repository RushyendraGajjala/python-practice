import pandas as pd
import datetime as dt

df1 = pd.DataFrame({
    "Emp_ID": [101, 102, 103, 104, 105, 106],
    "Name": ["Ravi", "Kiran", "Arjun", "Priya", "Rahul", "Sneha"],
    "Age": [21, 22, None, 24, 23, 25],
    "Gender": ["Male", "Male", "Male", "Female", "Male", "Female"]
})

df2 = pd.DataFrame({
    "Emp_ID": [101, 102, 103, 104, 105, 106],
    "Department": ["IT", "HR", None, "IT", None, "Finance"],
    "Salary": [30000, 35000, None, 45000, None, 50000],
    "Experience": [1, 2, 3, 4, 5, 6]
})

df3 = pd.DataFrame({
    "Emp_ID": [101, 102, 103, 104, 105, 106],
    "City": [None, None, None, "Hyderabad", None, "Mumbai"],
    "Email": ["ravi@gmail.com", None, None, None, None, "sneha@gmail.com"],
    "Projects": [2, 3, 1, 4, 2, 5]
})

merge = pd.merge(df1, df2, on="Emp_ID")
merge = pd.merge(merge, df3, on="Emp_ID")

merge["Age"] = merge["Age"].fillna(merge["Age"].mean())

merge["Aprx_Birth_Year"] = (dt.datetime.now().year) - merge["Age"]

drop_cols = merge.columns[merge.isnull().mean() > 0.5]

merge = merge.drop(columns=drop_cols)

print(merge)

# print(merge)