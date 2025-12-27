import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(18)
n = 1000

products = ["Laptop","Mobile","Headphones","Office Chair","Desk",
            "T-Shirt","Jeans","Shoes","Backpack"]

category_map = {
    "Laptop":"Electronics","Mobile":"Electronics","Headphones":"Electronics",
    "Office Chair":"Furniture","Desk":"Furniture",
    "T-Shirt":"Clothing","Jeans":"Clothing",
    "Shoes":"Accessories","Backpack":"Accessories"
}

start_date = datetime(2023,1,1)
end_date = datetime(2024,12,31)

data = {
    "OrderID":[f"ORD{10000+i}" for i in range(n)],
    "OrderDate":[(start_date + timedelta(
        days=np.random.randint(0,(end_date-start_date).days)
    )).strftime("%Y-%m-%d") for _ in range(n)],

    "Product":np.random.choice(products,n),
    "Category":None,
    "Region":np.random.choice(["South","North","East","West"],n),
    "Quantity":np.random.randint(1,10,n),
    "Price":np.random.randint(500,50000,n),
    "Discount":np.random.choice([0,5,10,15,20,30],n)
}

df = pd.DataFrame(data)

# Category mapping
df["Category"] = df["Product"].map(category_map)

# Sales calculations
df["TotalSales"] = (df["Quantity"] * df["Price"] * 
                    (1 - df["Discount"]/100)).round(2)

df["Cost"] = (df["TotalSales"] * np.random.uniform(0.55,0.75,n)).round(2)
df["Profit"] = (df["TotalSales"] - df["Cost"]).round(2)

# Save dataset
df.to_csv("Enterprise_Sales_Analytics_Dataset.csv", index=False)

print("✅ Dataset Created: Enterprise_Sales_Analytics_Dataset.csv")
print(df.head())