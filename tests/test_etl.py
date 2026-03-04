import pytest
import pandas as pd
import os
import sys

# Add src to path so we can import the etl module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from etl import extract, transform, load, create_synthetic_orders

def test_revenue_column_exists_and_non_negative():
    """Test that revenue column exists and has no negative values"""
    # Ensure synthetic data exists
    create_synthetic_orders()
    
    # Extract and transform data
    df = extract()
    df = transform(df)
    
    # Check that revenue column exists
    assert 'revenue' in df.columns, "Revenue column should exist"
    
    # Check that all revenue values are non-negative
    assert (df['revenue'] >= 0).all(), "All revenue values should be non-negative"
    
    # Check that revenue is calculated correctly
    expected_revenue = df['quantity'] * df['unit_price']
    pd.testing.assert_series_equal(df['revenue'], expected_revenue, check_dtype=False, check_names=False)

def test_missing_quantity_filled_with_one():
    """Test that missing quantities are filled with 1"""
    # Ensure synthetic data exists
    create_synthetic_orders()
    
    # Extract data
    df = extract()
    
    # Count missing quantities before transformation
    missing_before = df['quantity'].isna().sum()
    
    # Transform data
    df = transform(df)
    
    # Check that there are no missing quantities after transformation
    missing_after = df['quantity'].isna().sum()
    assert missing_after == 0, "There should be no missing quantities after transformation"
    
    # Check that quantity column is integer type
    assert df['quantity'].dtype == 'int64', "Quantity column should be integer type"
    
    # If there were missing values before, they should now be 1
    if missing_before > 0:
        # Find rows that were originally missing
        original_df = extract()
        missing_mask = original_df['quantity'].isna()
        filled_values = df.loc[missing_mask, 'quantity']
        assert (filled_values == 1).all(), "Missing quantities should be filled with 1"
