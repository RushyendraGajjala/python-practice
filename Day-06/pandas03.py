import pandas as pd

df = pd.read_csv("CSV_File/color_x11.csv")
df.to_excel("Excel_File/sample.xlsx", index=False)

print("Successfully saved as Excel file from CSV File")
