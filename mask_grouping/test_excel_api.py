#!/usr/bin/env python3
"""
Test script to verify Excel export API functionality for satellite droplet mode.
"""

import requests
import json

def test_excel_download():
    """Test the Excel download API endpoint."""
    
    # Test data - simulating satellite droplet analysis results
    test_data = {
        "group1_diameters": [10.5, 11.2, 9.8, 10.1, 12.3],  # Smaller satellites
        "group2_diameters": [25.4, 26.1, 24.8, 27.2, 25.9, 26.5, 24.3, 28.1],  # Larger droplets
        "filename": "test_satellite_droplet_export.xlsx"
    }
    
    try:
        print("🧪 Testing Excel export API for satellite droplet mode...")
        
        # Make POST request to the Excel download endpoint
        response = requests.post(
            'http://127.0.0.1:5003/download_excel',
            headers={'Content-Type': 'application/json'},
            data=json.dumps(test_data),
            timeout=30
        )
        
        print(f"📡 Response status code: {response.status_code}")
        print(f"📄 Response headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            # Save the Excel file
            with open('test_satellite_export_from_api.xlsx', 'wb') as f:
                f.write(response.content)
            
            print("✅ Excel export API test successful!")
            print(f"✅ Excel file saved as 'test_satellite_export_from_api.xlsx'")
            print(f"✅ File size: {len(response.content)} bytes")
            print(f"✅ Test data: Group1={len(test_data['group1_diameters'])} droplets, Group2={len(test_data['group2_diameters'])} droplets")
            return True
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

if __name__ == "__main__":
    success = test_excel_download()
    if success:
        print("\n🎉 Excel export functionality is working correctly!")
    else:
        print("\n❌ Excel export test failed!")
