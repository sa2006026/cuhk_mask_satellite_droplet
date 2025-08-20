#!/usr/bin/env python3
"""
Test script to create a clean Excel file and test the Excel generation.
"""

import pandas as pd
from io import BytesIO
import numpy as np

def create_test_excel():
    """Create a simple Excel file to test functionality."""
    try:
        print("Creating test Excel file...")
        
        # Sample data
        group1_diameters = [10.5, 11.2, 9.8, 10.1, 12.3]
        group2_diameters = [25.4, 26.1, 24.8, 27.2, 25.9]
        
        # Create Excel buffer
        excel_buffer = BytesIO()
        
        # Create DataFrame with proper handling
        max_length = max(len(group1_diameters), len(group2_diameters))
        group1_padded = group1_diameters + [''] * (max_length - len(group1_diameters))
        group2_padded = group2_diameters + [''] * (max_length - len(group2_diameters))
        
        # Create data DataFrame
        df = pd.DataFrame({
            'Group 1 Diameter (px)': group1_padded,
            'Group 2 Diameter (px)': group2_padded
        })
        
        # Create summary DataFrame
        summary_df = pd.DataFrame({
            'Group 1 Diameter (px)': [
                'Summary Statistics:',
                f'Count: {len(group1_diameters)}',
                f'Average: {np.mean(group1_diameters):.2f}',
                f'Min: {np.min(group1_diameters):.2f}',
                f'Max: {np.max(group1_diameters):.2f}',
                '',
                'Raw Data:'
            ],
            'Group 2 Diameter (px)': [
                'Summary Statistics:',
                f'Count: {len(group2_diameters)}',
                f'Average: {np.mean(group2_diameters):.2f}',
                f'Min: {np.min(group2_diameters):.2f}',
                f'Max: {np.max(group2_diameters):.2f}',
                '',
                'Raw Data:'
            ]
        })
        
        # Combine DataFrames
        final_df = pd.concat([summary_df, df], ignore_index=True)
        
        # Write to Excel with minimal formatting
        with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
            final_df.to_excel(writer, sheet_name='Satellite Droplet Data', index=False)
        
        # Check buffer
        excel_buffer.seek(0)
        buffer_size = len(excel_buffer.getvalue())
        print(f"Excel buffer size: {buffer_size} bytes")
        
        if buffer_size > 0:
            # Save test file
            with open('test_clean_excel.xlsx', 'wb') as f:
                f.write(excel_buffer.getvalue())
            print("✅ Clean Excel file created successfully!")
            return True
        else:
            print("❌ Excel buffer is empty")
            return False
            
    except Exception as e:
        print(f"❌ Error creating Excel file: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = create_test_excel()
    if success:
        print("🎉 Excel generation test passed!")
    else:
        print("❌ Excel generation test failed!")
