import pandas as pd

# Load the 4 datasets
orders = pd.read_csv(r'C:\Users\YAZHINI\OneDrive\Documents\hyperlocal-delivery-analysis\data\olist_orders_dataset.csv')
customers = pd.read_csv(r'C:\Users\YAZHINI\OneDrive\Documents\hyperlocal-delivery-analysis\data\olist_customers_dataset.csv')
payments = pd.read_csv(r'C:\Users\YAZHINI\OneDrive\Documents\hyperlocal-delivery-analysis\data\olist_order_payments_dataset.csv')
order_items = pd.read_csv(r'C:\Users\YAZHINI\OneDrive\Documents\hyperlocal-delivery-analysis\data\olist_order_items_dataset.csv')

# Quick look at orders
print(orders.shape)
print(orders.head())
print(orders.columns.tolist())

# Check missing values
print(orders.isnull().sum())

# Keep only delivered orders
orders_clean = orders[orders['order_status'] == 'delivered'].copy()

# Drop rows where delivery date is missing
orders_clean.dropna(subset=['order_delivered_customer_date', 'order_approved_at'], inplace=True)

print(orders_clean.shape)
print(orders_clean.isnull().sum())

# Convert date columns to datetime
date_cols = ['order_purchase_timestamp', 'order_approved_at', 
             'order_delivered_customer_date', 'order_estimated_delivery_date']

for col in date_cols:
    orders_clean[col] = pd.to_datetime(orders_clean[col])

# Calculate delivery time in hours
orders_clean['delivery_time_hours'] = (
    orders_clean['order_delivered_customer_date'] - orders_clean['order_purchase_timestamp']
).dt.total_seconds() / 3600

# Quick check
print(orders_clean['delivery_time_hours'].describe())

# Remove anomalies - delivery time over 30 days
orders_clean = orders_clean[orders_clean['delivery_time_hours'] <= 720]

# Also flag late deliveries (delivered after estimated date)
orders_clean['is_late'] = (
    orders_clean['order_delivered_customer_date'] > orders_clean['order_estimated_delivery_date']
)

print(orders_clean.shape)
print(orders_clean['is_late'].value_counts())

# Extract order hour (for peak hours analysis later)
orders_clean['order_hour'] = orders_clean['order_purchase_timestamp'].dt.hour

# Merge with customers to get city/state
orders_customers = orders_clean.merge(customers, on='customer_id', how='left')

# Merge with payments to get payment value
payments_agg = payments.groupby('order_id')['payment_value'].sum().reset_index()
orders_customers = orders_customers.merge(payments_agg, on='order_id', how='left')

# Final check
print(orders_customers.shape)
print(orders_customers.columns.tolist())

# Export clean CSV
orders_customers.to_csv(r'C:\Users\YAZHINI\OneDrive\Documents\hyperlocal-delivery-analysis\data\clean_orders.csv', index=False)
print("Done! Clean CSV exported.")