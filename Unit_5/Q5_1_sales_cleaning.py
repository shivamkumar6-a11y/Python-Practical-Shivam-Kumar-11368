# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": pd.date_range("2026-01-01", periods=15, freq="3D").strftime("%Y-%m-%d"),
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", np.nan, "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Furniture", "Grocery", "Electronics", "Grocery", "Furniture",
                 "Electronics", "Grocery", "Furniture", "Electronics", "Grocery", np.nan,
                 "Electronics", "Furniture", "Grocery"],
    "Product": ["Phone", "Chair", "Rice", "Laptop", "Oil", "Table", "Tablet", "Sugar",
                "Sofa", "Camera", "Tea", "Phone", "Laptop", "Desk", "Rice"],
    "Units_Sold": [5, 3, 20, np.nan, 15, 2, 6, 25, 1, 4, np.nan, 7, 3, 4, 18],
    "Unit_Price": [15000, 2500, 60, 55000, 120, np.nan, 22000, 45, 30000, 35000, 250, 15000, np.nan, 8000, 60],
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)          # 2 duplicate rows

print("Raw shape:", df.shape)
print("Missing values:\n", df.isna().sum())

df = df.drop_duplicates().reset_index(drop=True)
print("\nAfter removing duplicates:", df.shape)

for col in ("Units_Sold", "Unit_Price"):
    df[col] = df[col].fillna(df[col].median())                    # median imputation
for col in ("Region", "Category"):
    df[col] = df[col].fillna(df[col].mode()[0])                   # mode imputation
print("Missing after imputation:", int(df.isna().sum().sum()))

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]           # Series arithmetic

print("\nloc  - Region/Product/Total for rows 0-4:")
print(df.loc[0:4, ["Region", "Product", "Total_Sales"]])
print("\niloc - first 3 rows, first 4 columns:")
print(df.iloc[:3, :4])
print("\nloc filter - Total_Sales > 100000:")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])

print("\nGrouped by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:")
print(df.describe())

df.to_csv(os.path.join(BASE, "cleaned_sales.csv"), index=False)
print("\nSaved cleaned_sales.csv")
