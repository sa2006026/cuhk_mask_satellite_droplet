#!/usr/bin/env python3
"""
Test script to verify Excel download API works properly and creates valid Excel files.
"""

import requests
import json
import pandas as pd
from io import BytesIO

def test_excel_download_api():
    """Test the Excel download API endpoint with proper validation."""
    
    # Test data - simulating satellite droplet analysis results
    test_data = {
        "group1_diameters": [10.5, 11.2, 9.8, 10.1, 12.3],  # Smaller satellites
        "group2_diameters": [25.4, 26.1, 24.8, 27.2, 25.9, 26.5, 24.3, 28.1],  # Larger droplets
        "filename": "test_satellite_droplet_export.xlsx"
    }
    
    try:
        print("🧪 Testing Excel download API...")
        
        # Make POST request to the Excel download endpoint on new port
        response = requests.post(
            'http://127.0.0.1:5005/download_excel',
            headers={'Content-Type': 'application/json'},
            data=json.dumps(test_data),
            timeout=30
        )
        
        print(f"📡 Response status code: {response.status_code}")
        print(f"📄 Content type: {response.headers.get('Content-Type', 'Unknown')}")
        print(f"📄 Content length: {response.headers.get('Content-Length', 'Unknown')}")
        
        if response.status_code == 200:
            # Check if content type is correct
            expected_content_type = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            actual_content_type = response.headers.get('Content-Type', '')
            
            if expected_content_type in actual_content_type:
                print("✅ Content type is correct for Excel file")
            else:
                print(f"⚠️  Content type mismatch. Expected: {expected_content_type}, Got: {actual_content_type}")
            
            # Save the Excel file
            filename = 'test_downloaded_excel.xlsx'
            with open(filename, 'wb') as f:
                f.write(response.content)
            
            print(f"✅ Excel file saved as '{filename}'")
            print(f"✅ File size: {len(response.content)} bytes")
            
            # Try to validate the Excel file by reading it back
            try:
                # Read the downloaded Excel file to verify it's valid
                df = pd.read_excel(filename, sheet_name='Satellite Droplet Data')
                print(f"✅ Excel file validation: Successfully read {len(df)} rows")
                print(f"✅ Columns: {list(df.columns)}")
                
                # Check if data looks correct
                if len(df) > 0 and 'Group 1 Diameter (px)' in df.columns:
                    print("✅ Excel file structure looks correct")
                    return True
                else:
                    print("❌ Excel file structure is incorrect")
                    return False
                    
            except Exception as read_error:
                print(f"❌ Cannot read Excel file: {read_error}")
                return False
                
        else:
            print(f"❌ API request failed with status {response.status_code}")
            print(f"❌ Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def cleanup():
    """Clean up test files."""
    import os
    test_files = ['test_downloaded_excel.xlsx', 'test_clean_excel.xlsx']
    for file in test_files:
        if os.path.exists(file):
            os.remove(file)
            print(f"🧹 Cleaned up {file}")

if __name__ == "__main__":
    success = test_excel_download_api()
    if success:
        print("\n🎉 Excel download functionality is working correctly!")
        print("✅ Excel file is valid and can be opened in Excel")
    else:
        print("\n❌ Excel download test failed!")
    
    cleanup()
