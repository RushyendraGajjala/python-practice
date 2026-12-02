import pandas as pd

sales_data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1016, 1017, 1018, 1019, 1020],

    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", "South", "East", "West", "North", "South", "East", "West",
               "North", "South", "East", "West"],

    "Product_Category": ["Electronics", "Furniture", "Clothing", "Electronics",
                         "Furniture", "Clothing", "Electronics", "Furniture",
                         "Clothing", "Electronics", "Furniture", "Clothing",
                         "Electronics", "Furniture", "Clothing", "Electronics",
                         "Furniture", "Clothing", "Electronics", "Furniture"],

    "Product": ["Laptop", "Chair", "Shirt", "Mobile", "Table", "Jeans",
                "Headphones", "Sofa", "Jacket", "Tablet", "Desk", "Shoes",
                "Monitor", "Bed", "T-Shirt", "Keyboard", "Cabinet",
                "Sneakers", "Mouse", "Dining Table"],

    "Quantity": [2, 5, 10, 3, 2, 8, 6, 1, 4, 3, 2, 5, 4, 1, 12, 7, 3, 6, 10, 2],

    "Unit_Price": [55000, 3000, 800, 25000, 7000, 1500, 1200, 25000, 3500, 18000,
                   9000, 2200, 15000, 30000, 600, 900, 5000, 2800, 500, 12000],

    "Sales": [110000, 15000, 8000, 75000, 14000, 12000, 7200, 25000, 14000, 54000,
              18000, 11000, 60000, 30000, 7200, 6300, 15000, 16800, 5000, 24000]
}

df = pd.DataFrame(sales_data)

grouped1 = df.groupby("Region").sum()
print(grouped1)

print("\n---------------------\n")

grouped2 = df.groupby("Region").mean(numeric_only=True)
print(grouped2)