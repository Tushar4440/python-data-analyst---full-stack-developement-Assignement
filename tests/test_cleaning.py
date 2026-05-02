import pytest
import pandas as pd
import numpy as np
from clean_data import clean_customers, clean_orders, parse_date

def test_parse_date():
    assert parse_date('2024-01-01') == pd.Timestamp('2024-01-01')
    assert parse_date('01/02/2024') == pd.Timestamp('2024-02-01')
    assert parse_date('03-01-2024') == pd.Timestamp('2024-03-01')
    assert pd.isna(parse_date('invalid-date'))

def test_clean_customers_deduplication():
    data = {
        'customer_id': [1, 1],
        'name': ['Test', 'Test Duplicate'],
        'email': ['test@example.com', 'test@example.com'],
        'region': ['North', 'North'],
        'signup_date': ['2023-01-01', '2023-02-01']
    }
    df = pd.DataFrame(data)
    cleaned_df, init_count, dup_removed = clean_customers(df)
    
    assert len(cleaned_df) == 1
    assert dup_removed == 1
    # Should keep the most recent date
    assert cleaned_df.iloc[0]['signup_date'] == pd.Timestamp('2023-02-01')

def test_clean_orders_normalization():
    data = {
        'order_id': [1, 2, 3],
        'customer_id': [101, 102, 103],
        'product': ['A', 'B', 'C'],
        'amount': [100, None, 200],
        'order_date': ['2024-01-01', '2024-01-02', '2024-01-03'],
        'status': ['done', 'Canceled', 'Pending']
    }
    df = pd.DataFrame(data)
    # Mock median for amount
    # In clean_orders, it groups by product. Since products are different, median will be the same value
    cleaned_df, init_count, drop_count = clean_orders(df)
    
    assert cleaned_df.iloc[0]['status'] == 'completed'
    assert cleaned_df.iloc[1]['status'] == 'cancelled'
    assert cleaned_df.iloc[2]['status'] == 'pending'
    assert cleaned_df.iloc[1]['amount'] == 0 or pd.isna(cleaned_df.iloc[1]['amount']) # If median is NaN for single row
