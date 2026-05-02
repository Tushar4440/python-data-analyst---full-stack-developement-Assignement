import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

# Create data directories if they don't exist
os.makedirs('data/raw', exist_ok=True)

# 1. Generate Products
products_data = [
    {'product_id': 101, 'product_name': 'Laptop Pro', 'category': 'Electronics', 'unit_price': 1200},
    {'product_id': 102, 'product_name': 'Wireless Mouse', 'category': 'Accessories', 'unit_price': 25},
    {'product_id': 103, 'product_name': 'Monitor 4K', 'category': 'Electronics', 'unit_price': 400},
    {'product_id': 104, 'product_name': 'Mechanical Keyboard', 'category': 'Accessories', 'unit_price': 80},
    {'product_id': 105, 'product_name': 'USB-C Cable', 'category': 'Accessories', 'unit_price': 15},
]
products_df = pd.DataFrame(products_data)
products_df.to_csv('data/raw/products.csv', index=False)

# 2. Generate Customers (Messy)
customers = []
for i in range(1, 21):
    customers.append({
        'customer_id': i,
        'name': f'  Customer {i}  ', # Whitespace
        'email': f'customer{i}@example.com' if i % 5 != 0 else f'cust{i}invalid', # Malformed
        'region': 'North' if i % 3 == 0 else ('South' if i % 3 == 1 else ''), # Missing region
        'signup_date': (datetime(2023, 1, 1) + timedelta(days=i*10)).strftime('%Y-%m-%d')
    })

# Add a duplicate
customers.append({
    'customer_id': 1,
    'name': 'Customer 1 Duplicate',
    'email': 'customer1@example.com',
    'region': 'North',
    'signup_date': '2023-01-05' # Older date
})

customers_df = pd.DataFrame(customers)
customers_df.to_csv('data/raw/customers.csv', index=False)

# 3. Generate Orders (Messy)
orders = []
statuses = ['completed', 'pending', 'cancelled', 'refunded', 'done', 'canceled'] # 'done' and 'canceled' are variants
date_formats = ['%Y-%m-%d', '%d/%m/%Y', '%m-%d-%Y']

for i in range(1, 51):
    cust_id = np.random.randint(1, 25) # Some IDs won't match (21-24)
    prod = np.random.choice(products_df['product_name'].tolist() + ['Unknown Product']) # Some won't match
    
    # Mixed date formats
    base_date = datetime(2024, 1, 1) + timedelta(days=np.random.randint(0, 120))
    fmt = np.random.choice(date_formats)
    order_date = base_date.strftime(fmt)
    
    orders.append({
        'order_id': 1000 + i,
        'customer_id': cust_id if i % 10 != 0 else None, # Null customer_id
        'product': prod,
        'amount': np.random.uniform(10, 1500) if i % 8 != 0 else None, # Null amount
        'order_date': order_date,
        'status': np.random.choice(statuses)
    })

# Add a row where both IDs are null
orders.append({
    'order_id': None,
    'customer_id': None,
    'product': 'Ghost',
    'amount': 0,
    'order_date': '2024-01-01',
    'status': 'cancelled'
})

orders_df = pd.DataFrame(orders)
orders_df.to_csv('data/raw/orders.csv', index=False)

print("Synthetic data generated in data/raw/")
