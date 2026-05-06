import pandas as pd
import numpy as np

np.random.seed(42)

N = 1000

product_categories = ["Clothing", "Electronics", "Dairy", "Groceries", "Home Appliances", "Beauty", "Toys", "Bakery"]
customer_segments = ["Budget", "Regular", "Premium"]
payment_methods = ["Cash", "Card", "Online"]

price = np.random.normal(loc=50, scale=15, size=N).clip(5, 500)
quantity = np.random.normal(loc=3, scale=1, size=N).clip(1, 10).astype(int)
discount = np.random.normal(loc=10, scale=5, size=N).clip(0, 50)
rating = np.random.normal(loc=4, scale=0.5, size=N).clip(1, 5)

sales = price * quantity * (1 - discount/100)

df = pd.DataFrame({
    "Transaction_ID": range(1, N+1),
    "Product_Category": np.random.choice(product_categories, N),
    "Customer_Segment": np.random.choice(customer_segments, N),
    "Payment_Method": np.random.choice(payment_methods, N),
    "Price": price,
    "Quantity": quantity,
    "Discount (%)": discount,
    "Sales": sales,
    "Customer_Rating": rating,
    "Store_Visits_Per_Month": np.random.normal(loc=5, scale=2, size=N).clip(1, 20)
})

df.to_csv("lulu_synthetic_data.csv", index=False)
print("Dataset generated!")