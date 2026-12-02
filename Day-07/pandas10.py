import pandas as pd

# Calculate summary statistics for grouped data

data = {
    "class": ["A", "C", "B", "B", "A", "C"],
    "score": [85, 96, 87, 90, 93, 82],
    "age": [23, 22, 25, 21, 22, 20],
}

df = pd.DataFrame(data)
print(f"original dataset\n{df}")

print("\n-------------------\n")

stats = df.groupby("class").agg({
    "score": ["mean","max","min"],
    "age": ["mean","max","min"]
})

print(stats)