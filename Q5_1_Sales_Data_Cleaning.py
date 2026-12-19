# Name: YOUR NAME
# Roll Number: YOUR ROLL NUMBER
# Unit: 5 | Question: 5.1
# Sales data cleaning and aggregation using Pandas

import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(101, 116)),
    "Date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04",
             "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08",
             "2026-01-09", "2026-01-10", "2026-01-11", "2026-01-12",
             "2026-01-13", "2026-01-14", "2026-01-15"],
    "Region": ["North", "South", "East", "West", "North", "South", "East",
               "West", "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing", "Food"],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Jeans", "Tea", "Mouse",
                "Jacket", "Wheat", "Tablet", "Shoes", "Coffee", "Keyboard",
                "Dress", "Oil"],
    "Units_Sold": [2, 5, 10, 1, np.nan, 8, 4, 3, 12, 2, 6, 5, 3, 4, 7],
    "Unit_Price": [15000, 800, 60, 50000, 1200, 200, 500, 2500, 55,
                   18000, 1500, np.nan, 700, 1800, 140]
}

df = pd.DataFrame(data)
# Add two duplicate rows intentionally
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("--- ORIGINAL DATA ---")
print(df)

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Series arithmetic: aligned Series are multiplied by matching index
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\n--- CLEANED DATA ---")
print(df)
print("\nFirst five rows using iloc:")
print(df.iloc[:5])
print("\nNorth region using loc:")
print(df.loc[df["Region"] == "North"])

print("\n--- REGION SUMMARY ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- CATEGORY SUMMARY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
