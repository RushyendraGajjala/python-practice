import pandas as pd

sales_data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008,
                 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1016,
                 1017, 1018, 1019, 1020],

    "Year": [2022, 2022, 2022, 2022, 2023, 2023, 2023, 2023,
             2024, 2024, 2024, 2024, 2022, 2023, 2024, 2022,
             2023, 2024, 2022, 2023],

    "Region": ["North", "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East", "West",
               "South", "East", "West", "East", "North", "South",
               "West", "North"],

    "Product_Category": ["Electronics", "Furniture", "Clothing", "Electronics",
                         "Furniture", "Clothing", "Electronics", "Furniture",
                         "Clothing", "Electronics", "Furniture", "Clothing",
                         "Electronics", "Furniture", "Clothing", "Furniture",
                         "Electronics", "Furniture", "Clothing", "Electronics"],

    "Quantity": [5, 3, 10, 4, 6, 8, 3, 2, 12, 5, 4, 7, 6, 3, 9, 2, 8, 5, 4, 6],

    "Sales": [50000, 30000, 12000, 40000, 60000, 16000, 45000, 25000,
              18000, 75000, 40000, 14000, 55000, 35000, 20000, 22000,
              80000, 50000, 10000, 65000]
}

df = pd.DataFrame(sales_data)

pivot = df.pivot_table(values="Sales", index="Year", columns="Region",aggfunc="sum")

print(pivot)