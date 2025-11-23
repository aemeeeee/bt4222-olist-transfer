#!/usr/bin/env python3
import pandas as pd
import os
import gzip
import pickle
from pathlib import Path

def create_pickle(df, output_path, name):
    """Save a dataframe as a compressed pickle file and return its size in MB"""
    try:
        with gzip.open(output_path, 'wb') as f:
            pickle.dump(df, f, protocol=pickle.HIGHEST_PROTOCOL)
        size_mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"✓ Saved {name} ({size_mb:.2f} MB)")
        return True
    except Exception as e:
        print(f"✗ Error saving {name}: {str(e)}")
        return False

def main():
    # Get the script's directory
    script_dir = Path(__file__).resolve().parent
    
    # Create directories if they don't exist
    raw_dir = script_dir / "data" / "raw_csv"
    processed_dir = script_dir / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    processed_dir.mkdir(parents=True, exist_ok=True)

    # Dictionary of dataset names and their file paths
    datasets = {
        'customers': 'olist_customers_dataset.csv',
        'geolocation': 'olist_geolocation_dataset.csv',
        'order_items': 'olist_order_items_dataset.csv',
        'order_payments': 'olist_order_payments_dataset.csv',
        'order_reviews': 'olist_order_reviews_dataset.csv',
        'orders': 'olist_orders_dataset.csv',
        'products': 'olist_products_dataset.csv',
        'sellers': 'olist_sellers_dataset.csv',
        'category_translation': 'product_category_name_translation.csv'
    }

    # Process each dataset
    successful = 0
    total = len(datasets)

    for name, filename in datasets.items():
        input_path = raw_dir / filename
        output_path = processed_dir / f"{name}.pkl.gz"
        
        try:
            # Read CSV
            print(f"Reading {filename}...")
            df = pd.read_csv(input_path)
            
            # Save as pickle
            if create_pickle(df, output_path, name):
                successful += 1
                
        except Exception as e:
            print(f"✗ Error processing {filename}: {str(e)}")

    print(f"\nSummary: Successfully processed {successful}/{total} datasets")

if __name__ == "__main__":
    main()