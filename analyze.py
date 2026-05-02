import pandas as pd
import pathlib
import argparse
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# Base directory for relative paths
BASE_DIR = pathlib.Path(__file__).parent

def load_data(file_path):
    """Load CSV data with basic error handling."""
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError:
        logger.error(f"File not found: {file_path}")
        return pd.DataFrame()

def run_analysis(processed_dir, raw_dir):
    # 1. Load Data
    cust_df = load_data(processed_dir / 'customers_clean.csv')
    order_df = load_data(processed_dir / 'orders_clean.csv')
    prod_df = load_data(raw_dir / 'products.csv')
    
    if cust_df.empty or order_df.empty or prod_df.empty:
        logger.error("Missing required datasets. Aborting analysis.")
        return

    # 2. Merging
    # Left-join orders onto customers
    orders_with_customers = pd.merge(order_df, cust_df, on='customer_id', how='left')
    
    # Left-join products onto the result
    # orders.product matches products.product_name
    full_data = pd.merge(orders_with_customers, prod_df, left_on='product', right_on='product_name', how='left')
    
    # Report missing matches
    missing_cust = orders_with_customers['name'].isna().sum()
    missing_prod = full_data['product_id'].isna().sum()
    logger.info(f"Orders with no matching customer: {missing_cust}")
    logger.info(f"Orders with no matching product: {missing_prod}")

    # 3. Monthly Revenue Trend (Completed orders only)
    completed_orders = full_data[full_data['status'] == 'completed']
    monthly_revenue = completed_orders.groupby('order_year_month')['amount'].sum().reset_index()
    monthly_revenue.rename(columns={'amount': 'total_revenue'}, inplace=True)
    monthly_revenue.to_csv(processed_dir / 'monthly_revenue.csv', index=False)

    # 4. Top Customers (Top 10 by spend)
    top_customers = completed_orders.groupby(['customer_id', 'name', 'region'])['amount'].sum().reset_index()
    top_customers.rename(columns={'amount': 'total_spend'}, inplace=True)
    top_customers = top_customers.sort_values('total_spend', ascending=False).head(10)
    
    # Churn Flag: no completed orders in past 90 days from latest date in dataset
    latest_date = pd.to_datetime(order_df['order_date']).max()
    ninety_days_ago = latest_date - pd.Timedelta(days=90)
    
    def check_churn(cust_id):
        cust_orders = completed_orders[completed_orders['customer_id'] == cust_id]
        if cust_orders.empty: return True
        last_order_date = pd.to_datetime(cust_orders['order_date']).max()
        return last_order_date < ninety_days_ago

    top_customers['churned'] = top_customers['customer_id'].apply(check_churn)
    top_customers.to_csv(processed_dir / 'top_customers.csv', index=False)

    # 5. Category Performance
    cat_performance = full_data.groupby('category').agg({
        'amount': ['sum', 'mean', 'count']
    }).reset_index()
    cat_performance.columns = ['category', 'total_revenue', 'avg_order_value', 'order_count']
    cat_performance.to_csv(processed_dir / 'category_performance.csv', index=False)

    # 6. Regional Analysis
    # Number of customers per region
    reg_cust = cust_df.groupby('region')['customer_id'].nunique().reset_index(name='customer_count')
    # KPIs from full_data
    reg_kpis = full_data.groupby('region').agg({
        'order_id': 'count',
        'amount': 'sum'
    }).reset_index()
    reg_kpis.columns = ['region', 'order_count', 'total_revenue']
    
    regional_analysis = pd.merge(reg_cust, reg_kpis, on='region', how='outer').fillna(0)
    regional_analysis['avg_revenue_per_customer'] = regional_analysis['total_revenue'] / regional_analysis['customer_count']
    regional_analysis.to_csv(processed_dir / 'regional_analysis.csv', index=False)

    logger.info("Analysis complete. Outputs saved in data/processed/")

def main():
    parser = argparse.ArgumentParser(description="Analyze processed data.")
    parser.add_argument('--processed_dir', default=str(BASE_DIR / 'data' / 'processed'), help="Directory with cleaned CSVs")
    parser.add_argument('--raw_dir', default=str(BASE_DIR / 'data' / 'raw'), help="Directory with products catalog")
    args = parser.parse_args()
    
    run_analysis(pathlib.Path(args.processed_dir), pathlib.Path(args.raw_dir))

if __name__ == "__main__":
    main()
