import os
import warnings
import pandas as pd
import wbgapi as wb

# Silencing future warnings to keep the terminal output clean for reviewers
warnings.filterwarnings("ignore", category=FutureWarning)

# ==========================================
# 1. SETTINGS & CLOUD AUTHENTICATION
# ==========================================
# Security Note: Ensure you have set the GOOGLE_APPLICATION_CREDENTIALS 
# environment variable in your terminal before running this script.
# Example: export GOOGLE_APPLICATION_CREDENTIALS="service_account.json"

PROJECT_ID = 'talent-arbitrage-2026' 
DATASET_TABLE = 'global_labor_data.talent_trends'

def get_labor_data():
    print("Connecting to World Bank API...")
    
    # Indicators: Unemployment (%) and Net Migration (Count)
    indicators = {'SL.UEM.TOTL.ZS': 'unemployment_rate', 'SM.POP.NETM': 'net_migration'}
    
    # Target 'all' for a global dataset across 235 countries
    countries = 'all' 
    
    # Fetch data for the last 11 years (2014-2025) to match portfolio timeline
    print("Extracting historical macroeconomic data (2014-2025)...")
    df = wb.data.DataFrame(indicators.keys(), countries, mrv=11).reset_index()
    
    # ==========================================
    # 2. DATA TRANSFORMATION
    # ==========================================
    # Melting the data from wide format to long format
    df = df.melt(id_vars=['economy', 'series'], var_name='year', value_name='value')
    df['year'] = df['year'].str.replace('YR', '').astype(int)
    
    # Pivot so unemployment and migration become distinct columns
    df = df.pivot_table(index=['economy', 'year'], columns='series', values='value').reset_index()
    df.rename(columns=indicators, inplace=True)
    
    # ==========================================
    # 3. INTERPOLATION & CLEANING
    # ==========================================
    df['report_month'] = 1
    df.rename(columns={'economy': 'country_code', 'year': 'report_year'}, inplace=True)
    
    # Calculate Stability Index (The Custom Arbitrage Logic)
    # Formula: (Unemployment / 10) + (Net Migration / 1,000,000)
    df['stability_index'] = (df['unemployment_rate'] / 10) + (df['net_migration'] / 1000000)
    
    # Drop rows with missing critical data to prevent dashboard skewing
    df = df.dropna(subset=['unemployment_rate', 'stability_index'])
    
    return df

# ==========================================
# 4. EXECUTE PIPELINE & UPLOAD TO BIGQUERY
# ==========================================
if __name__ == "__main__":
    try:
        processed_data = get_labor_data()
        print(f"Transformation complete. Uploading {len(processed_data)} rows to BigQuery...")
        
        # Upload using pandas-gbq (automatically uses the environment credentials)
        processed_data.to_gbq(
            destination_table=DATASET_TABLE,
            project_id=PROJECT_ID,
            if_exists='replace' # Replaces historical data with the fresh global dataset
        )
        print("Success! The Global Talent Database is now live in the Cloud.")
        
    except Exception as e:
        print(f"Pipeline Error: {e}")
        print("Troubleshooting: Did you remember to set your GOOGLE_APPLICATION_CREDENTIALS environment variable?")