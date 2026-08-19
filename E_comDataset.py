import numpy as np

# PROCESSED E-COMMERCE DATASET

import pandas as pd

# 1. LOAD THE THREE DATASETS
# ============================================================

df_orders = pd.read_csv(
    r"C:\Users\DELL\IDRA1st\ProcessedEcommerceDataset\Day9_Orders.csv"
)

df_customers = pd.read_csv(r"C:\Users\DELL\IDRA1st\ProcessedEcommerceDataset\Day9_Customers.csv")

df_products = pd.read_csv(r"C:\Users\DELL\IDRA1st\ProcessedEcommerceDataset\Day9_Products.csv")

print("========== ORDERS DATA ==========")
print(df_orders.head())

print("\n========== CUSTOMERS DATA ==========")
print(df_customers.head())

print("\n========== PRODUCTS DATA ==========")
print(df_products.head())


# ============================================================
# 2. CHECK DATASET INFORMATION
# ============================================================

print("\n========== ORDERS INFORMATION ==========")
print(df_orders.info())

print("\n========== CUSTOMERS INFORMATION ==========")
print(df_customers.info())

print("\n========== PRODUCTS INFORMATION ==========")
print(df_products.info())


# ============================================================
# 3. CHECK MISSING VALUES
# ============================================================

print("\n========== MISSING VALUES ==========")

print("\nOrders:")
print(df_orders.isnull().sum())

print("\nCustomers:")
print(df_customers.isnull().sum())

print("\nProducts:")
print(df_products.isnull().sum())


# ============================================================
# 4. REMOVE EXTRA SPACES FROM COLUMN NAMES
# ============================================================

df_orders.columns = df_orders.columns.str.strip()
df_customers.columns = df_customers.columns.str.strip()
df_products.columns = df_products.columns.str.strip()


# ============================================================
# 5. CLEAN STRING COLUMNS
# ============================================================

df_orders["Payment_Method"] = df_orders["Payment_Method"].str.strip()
df_orders["Order_Status"] = df_orders["Order_Status"].str.strip()

df_customers["Customer_Name"] = df_customers["Customer_Name"].str.strip()
df_customers["City"] = df_customers["City"].str.strip()
df_customers["Region"] = df_customers["Region"].str.strip()
df_customers["Membership_Type"] = (
    df_customers["Membership_Type"].str.strip()
)

df_products["Product_Name"] = df_products["Product_Name"].str.strip()
df_products["Category"] = df_products["Category"].str.strip()
df_products["Brand"] = df_products["Brand"].str.strip()


# ============================================================
# 6. CONVERT DATA TYPES
# ============================================================

# Convert Order_Date into datetime
df_orders["Order_Date"] = pd.to_datetime(
    df_orders["Order_Date"],
    errors="coerce"
)

# Convert numeric columns
df_orders["Quantity"] = pd.to_numeric(
    df_orders["Quantity"],
    errors="coerce"
)

df_products["Unit_Price"] = pd.to_numeric(
    df_products["Unit_Price"],
    errors="coerce"
)


# ============================================================
# 7. DATETIME OPERATIONS
# ============================================================

# Extract Year
df_orders["Order_Year"] = df_orders["Order_Date"].dt.year

# Extract Month number
df_orders["Order_Month"] = df_orders["Order_Date"].dt.month

# Extract Month name
df_orders["Order_Month_Name"] = (
    df_orders["Order_Date"].dt.month_name()
)

# Extract Day
df_orders["Order_Day"] = df_orders["Order_Date"].dt.day

# Extract Day of Week
df_orders["Order_Day_Name"] = (
    df_orders["Order_Date"].dt.day_name()
)

print("\n========== DATETIME COLUMNS ==========")
print(
    df_orders[
        [
            "Order_Date",
            "Order_Year",
            "Order_Month",
            "Order_Month_Name",
            "Order_Day",
            "Order_Day_Name"
        ]
    ].head()
)


# ============================================================
# 8. MERGE ORDERS WITH CUSTOMERS
# ============================================================

orders_customers = pd.merge(
    df_orders,
    df_customers,
    on="Customer_ID",
    how="left"
)

print("\n========== ORDERS + CUSTOMERS ==========")
print(orders_customers.head())


# ============================================================
# 9. MERGE WITH PRODUCTS
# ============================================================

processed_df = pd.merge(
    orders_customers,
    df_products,
    on="Product_ID",
    how="left"
)

print("\n========== FINAL MERGED DATA ==========")
print(processed_df.head())


# ============================================================
# 10. CREATE NEW COLUMN USING APPLY()
# ============================================================

# Calculate total price before any discount
processed_df["Total_Price"] = (
    processed_df["Quantity"] *
    processed_df["Unit_Price"]
)

# Create a price category using apply()
def price_category(price):
    if price < 1000:
        return "Low"
    elif price < 5000:
        return "Medium"
    else:
        return "High"


processed_df["Price_Category"] = (
    processed_df["Unit_Price"].apply(price_category)
)


# ============================================================
# 11. CREATE QUANTITY CATEGORY USING APPLY()
# ============================================================

def quantity_category(quantity):
    if quantity == 1:
        return "Single Item"
    elif quantity <= 3:
        return "Small Order"
    else:
        return "Large Order"


processed_df["Quantity_Category"] = (
    processed_df["Quantity"].apply(quantity_category)
)


# ============================================================
# 12. CREATE ORDER VALUE CATEGORY USING APPLY()
# ============================================================

def order_value_category(value):
    if value < 2000:
        return "Low Value"
    elif value < 5000:
        return "Medium Value"
    else:
        return "High Value"


processed_df["Order_Value_Category"] = (
    processed_df["Total_Price"].apply(order_value_category)
)


# ============================================================
# 13. CREATE CUSTOMER TYPE USING APPLY()
# ============================================================

def customer_type(membership):
    if membership == "Premium":
        return "Premium Customer"
    elif membership == "Regular":
        return "Regular Customer"
    else:
        return "New Customer"


processed_df["Customer_Type"] = (
    processed_df["Membership_Type"].apply(customer_type)
)


# ============================================================
# 14. USE CONCAT()
# ============================================================

# Demonstration of concat() by combining two portions
# of the processed DataFrame.

part1 = processed_df.iloc[:5]
part2 = processed_df.iloc[5:10]

concat_demo = pd.concat(
    [part1, part2],
    ignore_index=True
)

print("\n========== CONCAT DEMONSTRATION ==========")
print(concat_demo.head(10))


# ============================================================
# 15. REORDER COLUMNS
# ============================================================

processed_df = processed_df[
    [
        "Order_ID",
        "Order_Date",
        "Order_Year",
        "Order_Month",
        "Order_Month_Name",
        "Order_Day",
        "Order_Day_Name",
        "Customer_ID",
        "Customer_Name",
        "City",
        "Region",
        "Membership_Type",
        "Customer_Type",
        "Product_ID",
        "Product_Name",
        "Category",
        "Brand",
        "Unit_Price",
        "Quantity",
        "Total_Price",
        "Price_Category",
        "Quantity_Category",
        "Order_Value_Category",
        "Payment_Method",
        "Order_Status"
    ]
]


# ============================================================
# 16. SORT FINAL DATASET
# ============================================================

processed_df = processed_df.sort_values(
    by="Order_Date"
).reset_index(drop=True)


# ============================================================
# 17. FINAL DATASET INFORMATION
# ============================================================

print("\n========== FINAL PROCESSED DATASET ==========")

print("\nShape:")
print(processed_df.shape)

print("\nColumns:")
print(processed_df.columns.tolist())

print("\nFirst 10 rows:")
print(processed_df.head(10))

print("\nData Types:")
print(processed_df.dtypes)

print("\nMissing Values:")
print(processed_df.isnull().sum())


# ============================================================
# 18. SOME USEFUL ANALYSIS
# ============================================================

print("\n========== BASIC ANALYSIS ==========")

print("\nTotal Orders:")
print(processed_df["Order_ID"].nunique())

print("\nTotal Quantity Sold:")
print(processed_df["Quantity"].sum())

print("\nTotal Order Value:")
print(processed_df["Total_Price"].sum())

print("\nSales by Category:")
print(
    processed_df.groupby("Category")["Total_Price"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by City:")
print(
    processed_df.groupby("City")["Total_Price"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Payment Method:")
print(
    processed_df.groupby("Payment_Method")["Total_Price"]
    .sum()
    .sort_values(ascending=False)
)


# ============================================================
# 19. EXPORT FINAL PROCESSED DATASET
# ============================================================

output_path = (
    r"C:\Users\DELL\IDRA1st\ProcessedEcommerceDataset"
    r"\Day9_Processed_Ecommerce_Dataset.csv"
)

processed_df.to_csv(
    output_path,
    index=False
)

print("\n============================================")
print("PROCESSING COMPLETED SUCCESSFULLY!")
print("============================================")

print("\nFinal dataset saved at:")
print(output_path)