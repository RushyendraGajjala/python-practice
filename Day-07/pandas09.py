import pandas as pd

data = {
    "Name": ["Ravi", "Kiran", "Priya", "Arjun", "Sneha"],
    "Gender": ["Male", "Male", "Female", "Male", "Female"],
    "Department": ["IT", "HR", "Finance", "IT", "HR"]
}

df = pd.DataFrame(data)

print(df)

encoded = pd.get_dummies(df, columns=["Gender", "Department"], dtype=int)

print(encoded)