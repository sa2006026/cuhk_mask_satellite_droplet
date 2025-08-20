#!/usr/bin/env python3
"""
Test script to verify Excel export functionality for satellite droplet mode.
"""

import pandas as pd
from io import BytesIO
import sys

def test_excel_export():
    """Test the Excel export functionality."""
    try:
        print("Testing Excel export functionality...")
        
        # Sample data similar to what the app would generate
        group1_diameters = [10.5, 11.2, 9.8, 10.1, 12.3]
        group2_diameters = [25.4, 26.1, 24.8, 27.2, 25.9]
        
        # Create Excel file in memory
        excel_buffer = BytesIO()
        
        # Determine the maximum length to pad shorter lists
        max_length = max(len(group1_diameters), len(group2_diameters))
        
        # Pad shorter lists with empty strings
        group1_padded = group1_diameters + [''] * (max_length - len(group1_diameters))
        group2_padded = group2_diameters + [''] * (max_length - len(group2_diameters))
        
        # Create DataFrame
        df = pd.DataFrame({
            'Group 1 Diameter (px)': group1_padded,
            'Group 2 Diameter (px)': group2_padded
        })
        
        # Create summary statistics
        summary_data = {
            'Group 1 Diameter (px)': [
                f"Count: {len(group1_diameters)}",
                f"Mean: {sum(group1_diameters)/len(group1_diameters):.2f}",
                f"Min: {min(group1_diameters):.2f}",
                f"Max: {max(group1_diameters):.2f}"
            ],
            'Group 2 Diameter (px)': [
                f"Count: {len(group2_diameters)}",
                f"Mean: {sum(group2_diameters)/len(group2_diameters):.2f}",
                f"Min: {min(group2_diameters):.2f}",
                f"Max: {max(group2_diameters):.2f}"
            ]
        }
        
        summary_df = pd.DataFrame(summary_data)
        
        # Combine summary and data
        final_df = pd.concat([summary_df, df], ignore_index=True)
        
        # Write to Excel buffer
        with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
            final_df.to_excel(writer, sheet_name='Satellite Droplet Data', index=False)
            
            # Get the workbook and worksheet to format
            workbook = writer.book
            worksheet = writer.sheets['Satellite Droplet Data']
            
            # Auto-adjust column widths
            for column in worksheet.columns:
                max_length = 0
                column_letter = column[0].column_letter
                
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[column_letter].width = adjusted_width
        
        # Reset buffer position
        excel_buffer.seek(0)
        
        # Save test file to verify
        with open('test_satellite_export.xlsx', 'wb') as f:
            f.write(excel_buffer.getvalue())
        
        print("✅ Excel export test successful!")
        print("✅ Test file saved as 'test_satellite_export.xlsx'")
        print(f"✅ Summary: Group1={len(group1_diameters)} droplets, Group2={len(group2_diameters)} droplets")
        
        return True
        
    except Exception as e:
        print(f"❌ Excel export test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_excel_export()
    sys.exit(0 if success else 1)
