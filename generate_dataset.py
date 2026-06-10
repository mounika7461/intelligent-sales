import pandas as pd
import numpy as np

np.random.seed(42)

products = {
    "Laptop": "Electronics",
    "Mobile": "Electronics",
    "Tablet": "Electronics",
    "Headphones": "Accessories",
    "Smartwatch": "Wearables",
    "Speaker": "Accessories",
    "Monitor": "Electronics",
    "Keyboard": "Accessories",
    "Mouse": "Accessories",
    "Printer": "Electronics"
}

regions = [
    "North",
    "South",
    "East",
    "West",
    "Central"
]

rows = []

for i in range(1, 501):

    product = np.random.choice(list(products.keys()))
    category = products[product]

    region = np.random.choice(regions)

    units_sold = np.random.randint(1, 30)

    price = np.random.randint(2000, 60000)

    revenue = units_sold * price

    inventory = np.random.randint(50, 500)

    lead_time = np.random.randint(2, 10)

    order_cost = np.random.randint(200, 1000)

    holding_cost = np.random.randint(20, 100)

    rows.append([
        f"2025-{np.random.randint(1,13):02d}-{np.random.randint(1,29):02d}",
        product,
        category,
        region,
        f"C{i:03}",
        units_sold,
        price,
        revenue,
        inventory,
        lead_time,
        order_cost,
        holding_cost
    ])

df = pd.DataFrame(rows, columns=[
    "Date",
    "Product",
    "Category",
    "Region",
    "Customer_ID",
    "Units_Sold",
    "Price",
    "Revenue",
    "Inventory",
    "Lead_Time",
    "Order_Cost",
    "Holding_Cost"
])

df.to_csv("data/raw/sample_sales.csv", index=False)

print("===================================")
print("Dataset created successfully!")
print("Shape:", df.shape)
print("Saved to: data/raw/sample_sales.csv")
print("===================================")