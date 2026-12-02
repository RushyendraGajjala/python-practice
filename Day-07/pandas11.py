import pandas as pd

# Grouping Data by a Categorical column

data = {
    "class": ["A", "C", "B", "B", "A", "C"],
    "score": [85, 96, 87, 90, 93, 82],
    "Age": [23, 22, 25, 21, 22, 20],
}

df = pd.DataFrame(data)
print(f"original dataset\n{df}")

print("\n-------------------\n")

grouped1 = df.groupby("class").mean()

print(grouped1)

print("\n-------------------\n")

grouped2 = df.groupby("class").agg({"score":["mean","max","min"]})

print(grouped2)