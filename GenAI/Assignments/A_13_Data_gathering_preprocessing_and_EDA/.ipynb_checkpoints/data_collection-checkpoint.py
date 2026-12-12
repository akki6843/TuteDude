"""
Code to collect different data sets for JSON file, CSV file, and database file 
This is a preparatory file and not part of the assignment itself. 
"""

import os
import kagglehub
import pandas as pd

# 1. Download dataset and get folder path
path = kagglehub.dataset_download("olistbr/brazilian-ecommerce")

# 2. Load the relevant CSV files
orders = pd.read_csv(os.path.join(path, "olist_orders_dataset.csv"))
items = pd.read_csv(os.path.join(path, "olist_order_items_dataset.csv"))
payments = pd.read_csv(os.path.join(path, "olist_order_payments_dataset.csv"))
customers = pd.read_csv(os.path.join(path, "olist_customers_dataset.csv"))
products = pd.read_csv(os.path.join(path, "olist_products_dataset.csv"))
translations = pd.read_csv(os.path.join(path, "product_category_name_translation.csv"))

# 3. Translate Portuguese product category names to English
products = products.merge(translations, on="product_category_name", how="left")

# 4. Aggregate payments by order_id to prevent row duplication on many-to-many joins
payments_agg = (
    payments.groupby("order_id", as_index=False)
    .agg(
        total_payment_value=("payment_value", "sum"),
        payment_installments=("payment_installments", "max"),
        payment_methods=("payment_type", lambda x: ", ".join(x.unique())),
    )
)

# 5. Merge into a single item-level master DataFrame
master_df = (
    items.merge(orders, on="order_id", how="inner")
    .merge(customers, on="customer_id", how="left")
    .merge(products, on="product_id", how="left")
    .merge(payments_agg, on="order_id", how="left")
)

print(f"Master DataFrame shape: {master_df.shape}")
print(master_df.head())



# Setting output directory for saving the CSV and JSON files
output_dir = "GenAI\\Assignments\\A_13_Data_gathering_preprocessing_and_EDA\\data"

# Save the master DataFrame to a CSV file
output_csv = os.path.join(output_dir, "Brazilian_Ecommerce.csv")
master_df.to_csv(output_csv, index=False)



# Define where you want to save the JSON file
json_path = os.path.join(output_dir, "Brazilian_Ecommerce.json")

# Convert and save the DataFrame to JSON
master_df.to_json(json_path, orient="records", indent=4)

print(f"Data saved successfully to {json_path}")

# Setting up SQLite database connection and saving the DataFrame to a database file

import sqlite3

db_path = os.path.join(output_dir, "my_database.db")
table_name = "brazilian_ecommerce"

# Create the SQLite database file (if it does not exist) and open a connection
conn = sqlite3.connect(db_path)

try:
    # 2. Store the DataFrame into the SQL table
    master_df.to_sql(
        name=table_name,
        con=conn,
        if_exists="replace",  # Options: "fail", "replace", "append"
        index=False,  # Set to True for index saved as a column
    )
    conn.commit()
finally:
    # 3. Always close the connection when finished
    conn.close()