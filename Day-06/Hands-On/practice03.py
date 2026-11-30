from datetime import date

import pandas as pd

dictt = [{
    "name": "Rishi",
    "dob": date(2004, 5, 19)
}]

df = pd.DataFrame(dictt)

dob = df["dob"].iloc[0]
curr = date.today()

age = curr.year - dob.year

print(age)

# df["age"] = age
df.insert(1, "age", age)


print(df)