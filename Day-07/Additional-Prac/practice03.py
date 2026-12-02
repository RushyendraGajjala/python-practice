from itertools import count

import pandas as pd

def variance_calc(values):
    mean = sum(values) / len(values)
    sq_deviation = [(x - mean) ** 2 for x in values]
    variance = sum(sq_deviation) / (len(values) - 1)
    return round(variance, 2)

sales_data = {
    "Employee_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                    109, 110, 111, 112, 113, 114, 115, 116],

    "Employee": ["Ravi", "Kiran", "Arjun", "Priya",
                 "Rahul", "Sneha", "Aman", "Neha",
                 "Vikram", "Anjali", "Rohit", "Meera",
                 "Varun", "Pooja", "Ajay", "Divya"],

    "Region": ["North", "North", "North", "North",
               "South", "South", "South", "South",
               "East", "East", "East", "East",
               "West", "West", "West", "West"],

    "Product_Category": ["Electronics", "Furniture", "Clothing", "Electronics",
                         "Furniture", "Clothing", "Electronics", "Furniture",
                         "Clothing", "Electronics", "Furniture", "Clothing",
                         "Electronics", "Furniture", "Clothing", "Electronics"],

    "Sales": [45000, 52000, 38000, 61000,
              32000, 48000, 55000, 41000,
              70000, 62000, 58000, 75000,
              25000, 35000, 42000, 30000]
}

df = pd.DataFrame(sales_data)

grouped = df.groupby("Region")["Sales"].agg(variance_calc)
print(grouped)