import pandas as pd
import sqlite3
import os
from datetime import datetime, timedelta
import random

def create_synthetic_orders():
    """Create synthetic orders data if raw file doesn't exist"""
    raw_path = "data/raw/orders.csv"
    
    if os.path.exists(raw_path):
        print(f"Raw data already exists at {raw_path}")
        return
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(raw_path), exist_ok=True)
    
    # Generate synthetic data
    products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", 
                "Webcam", "USB Cable", "Desk Lamp", "Chair", "Phone Stand"]
    
    data = []
    base_date = datetime(2024, 1, 1)
    
    for i in range(1, 31):  # 30 rows
        order_date = base_date + timedelta(days=random.randint(0, 90))
        product = random.choice(products)
        
        # Some orders have missing quantities (dirty data)
        if random.random() < 0.2:  # 20% chance of missing quantity
            quantity = ""
        else:
            quantity = random.randint(1, 10)
        
        unit_price = round(random.uniform(10.0, 500.0), 2)
        
        data.append({
            "order_id": f"ORD-{i:03d}",
            "order_date": order_date.strftime("%Y-%m-%d"),
            "product": product,
            "quantity": quantity,
            "unit_price": unit_price
        })
    
    df = pd.DataFrame(data)
    df.to_csv(raw_path, index=False)
    print(f"Created synthetic orders data at {raw_path}")

def extract():
    """Extract data from raw CSV"""
    raw_path = "data/raw/orders.csv"
    df = pd.read_csv(raw_path)
    print(f"Extracted {len(df)} rows from {raw_path}")
    return df

def transform(df):
    """Transform the data"""
    # Fill missing quantities with 1
    df['quantity'] = df['quantity'].fillna(1)
    
    # Convert data types
    df['quantity'] = df['quantity'].astype(int)
    df['unit_price'] = df['unit_price'].astype(float)
    
    # Create revenue column
    df['revenue'] = df['quantity'] * df['unit_price']
    
    print("Transformed data: filled missing quantities, converted types, calculated revenue")
    return df

def load(df):
    """Load data to CSV and SQLite database"""
    # Ensure directories exist
    os.makedirs("data/processed", exist_ok=True)
    os.makedirs("db", exist_ok=True)
    
    # Save to CSV
    processed_path = "data/processed/orders_clean.csv"
    df.to_csv(processed_path, index=False)
    print(f"Saved cleaned data to {processed_path}")
    
    # Save to SQLite database
    db_path = "db/orders.db"
    conn = sqlite3.connect(db_path)
    
    # Replace table if it exists
    df.to_sql('orders_clean', conn, if_exists='replace', index=False)
    conn.close()
    print(f"Saved cleaned data to SQLite database at {db_path}")

def calculate_kpis(df):
    """Calculate and print KPIs"""
    total_orders = len(df)
    total_revenue = df['revenue'].sum()
    top_product = df.groupby('product')['revenue'].sum().idxmax()
    
    print("\n=== KPIs ===")
    print(f"Total Orders: {total_orders}")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Top Product by Revenue: {top_product}")
    print("============")

def main():
    """Main ETL pipeline"""
    print("Starting ETL Pipeline...")
    
    # Create synthetic data if needed
    create_synthetic_orders()
    
    # Extract
    df = extract()
    
    # Transform
    df = transform(df)
    
    # Load
    load(df)
    
    # Calculate KPIs
    calculate_kpis(df)
    
    print("ETL Pipeline completed successfully!")

if __name__ == "__main__":
    main()
