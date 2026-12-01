import pandas as pd
import numpy as np

# Clean a Dataset by handling missing values and renaming columns

data = {
    "name": ["Alice", "Bob", "Brian", "Tina", "Jennifer", np.nan],
    "age": [25, np.nan, 24, 23, 25, 22],
    "score": [85, 89, np.nan, 92, 93, 94],
}

df = pd.DataFrame(data)

print(f"The original data\n{df}")

print("-------------------")

df["age"] = df["age"].fillna(df["age"].mean())
df["score"] = df["score"].interpolate()
print(df)

print("-------------------")

df = df.rename(columns={"name":"sname"})

print(df)
