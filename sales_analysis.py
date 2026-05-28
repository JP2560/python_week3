import pandas as pd

# Load CSV file
df = pd.read_csv("sales_data.csv")

# Display first rows
print("FIRST 5 ROWS")
print(df.head())

# Basic information
print("\nDATA INFO")
print(df.info())

# Total revenue
total_revenue = df["Total_Sales"].sum()

# Best selling product
best_product = df.groupby("Product")["Quantity"].sum().idxmax()

# Highest sale
highest_sale = df["Total_Sales"].max()

# Report
print("\nSALES REPORT")
print(f"Total Revenue: ₹{total_revenue}")
print(f"Best Selling Product: {best_product}")
print(f"Highest Single Sale: ₹{highest_sale}")