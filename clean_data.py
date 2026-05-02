import pandas as pd
import numpy as np
import pathlib
import argparse
import logging

# Setup logging for better visibility during script execution
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# Base directory for relative paths
BASE_DIR = pathlib.Path(__file__).parent

def parse_date(val):
    """
    Custom date parser supporting multiple formats commonly found in raw data.
    Returns pd.NaT if parsing fails for all formats.
    """
    if pd.isna(val) or val == '':
        return pd.NaT
    for fmt in ('%Y-%m-%d', '%d/%m/%Y', '%m-%d-%Y'):
        try:
            return pd.to_datetime(val, format=fmt)
        except (ValueError, TypeError):
            continue
    logger.warning(f"Could not parse date: {val}")
    return pd.NaT

def load_data(file_path):
    """Load CSV data with basic error handling."""
    try:
        df = pd.read_csv(file_path)
        if df.empty:
            logger.error(f"File {file_path} is empty.")
            return pd.DataFrame()
        return df
    except FileNotFoundError:
        logger.error(f"File not found: {file_path}")
        return pd.DataFrame()
    except Exception as e:
        logger.error(f"Error loading {file_path}: {e}")
        return pd.DataFrame()

def clean_customers(df):
    """Clean customers dataframe."""
    if df.empty: return df
    
    initial_count = len(df)
    
    # STEP 1: Standardize Dates
    df['signup_date'] = df['signup_date'].apply(parse_date)
    
    # STEP 2: Deduplication
    # We sort by date to ensure we keep the most recent signup record per customer
    df = df.sort_values('signup_date', ascending=False)
    df = df.drop_duplicates(subset='customer_id', keep='first')
    duplicates_removed = initial_count - len(df)
    
    # STEP 3: Email Cleaning & Validation
    df['email'] = df['email'].str.lower().str.strip()
    def is_valid_email(email):
        if pd.isna(email): return False
        return '@' in str(email) and '.' in str(email)
    
    df['is_valid_email'] = df['email'].apply(is_valid_email)
    
    # 4. Strip whitespace from name and region
    df['name'] = df['name'].str.strip()
    df['region'] = df['region'].str.strip()
    
    # 5. Fill missing region with 'Unknown'
    df['region'] = df['region'].fillna('Unknown').replace('', 'Unknown')
    
    return df, initial_count, duplicates_removed

def clean_orders(df):
    """Clean orders dataframe."""
    if df.empty: return df
    
    initial_count = len(df)
    
    # 1. Parse order_date
    df['order_date'] = df['order_date'].apply(parse_date)
    
    # 2. Drop rows where both customer_id and order_id are null
    df = df.dropna(subset=['customer_id', 'order_id'], how='all')
    unrecoverable_dropped = initial_count - len(df)
    
    # 3. Fill missing amount with median grouped by product
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
    df['amount'] = df.groupby('product')['amount'].transform(lambda x: x.fillna(x.median()))
    
    # 4. Normalize status
    status_map = {
        'done': 'completed',
        'canceled': 'cancelled',
        'completed': 'completed',
        'pending': 'pending',
        'cancelled': 'cancelled',
        'refunded': 'refunded'
    }
    df['status'] = df['status'].str.lower().str.strip().map(status_map).fillna('pending')
    
    # 5. Add order_year_month (YYYY-MM)
    df['order_year_month'] = df['order_date'].dt.strftime('%Y-%m')
    
    return df, initial_count, unrecoverable_dropped

def main():
    parser = argparse.ArgumentParser(description="Clean raw data CSVs.")
    parser.add_argument('--input_dir', default=str(BASE_DIR / 'data' / 'raw'), help="Directory containing raw CSVs")
    parser.add_argument('--output_dir', default=str(BASE_DIR / 'data' / 'processed'), help="Directory to save cleaned CSVs")
    args = parser.parse_args()
    
    input_dir = pathlib.Path(args.input_dir)
    output_dir = pathlib.Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Clean Customers
    logger.info("Cleaning customers.csv...")
    cust_df = load_data(input_dir / 'customers.csv')
    cleaned_cust_df, c_init, c_dup = clean_customers(cust_df)
    cleaned_cust_df.to_csv(output_dir / 'customers_clean.csv', index=False)
    
    # Clean Orders
    logger.info("Cleaning orders.csv...")
    order_df = load_data(input_dir / 'orders.csv')
    cleaned_order_df, o_init, o_drop = clean_orders(order_df)
    cleaned_order_df.to_csv(output_dir / 'orders_clean.csv', index=False)
    
    # Report
    print("\n" + "="*30)
    print("CLEANING REPORT")
    print("="*30)
    print(f"CUSTOMERS:")
    print(f"  Initial rows: {c_init}")
    print(f"  Duplicates removed: {c_dup}")
    print(f"  Final rows: {len(cleaned_cust_df)}")
    print(f"  Nulls per column:\n{cleaned_cust_df.isnull().sum()}")
    
    print(f"\nORDERS:")
    print(f"  Initial rows: {o_init}")
    print(f"  Unrecoverable rows dropped: {o_drop}")
    print(f"  Final rows: {len(cleaned_order_df)}")
    print(f"  Nulls per column:\n{cleaned_order_df.isnull().sum()}")
    print("="*30 + "\n")

if __name__ == "__main__":
    main()
