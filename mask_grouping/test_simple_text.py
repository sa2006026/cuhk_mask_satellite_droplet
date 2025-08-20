#!/usr/bin/env python3
"""
Simple test to verify text export function directly.
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from io import BytesIO
import numpy as np

def test_text_generation_directly():
    """Test the text generation logic directly without Flask."""
    
    # Sample data
    group1_diameters = [10.5, 11.2, 9.8, 10.1, 12.3]
    group2_diameters = [25.4, 26.1, 24.8, 27.2, 25.9]
    filename = "test_direct_export.txt"
    
    print("🧪 Testing text generation directly...")
    
    try:
        # Create text content (copied from app.py)
        text_content = []
        text_content.append("=" * 60)
        text_content.append("SATELLITE DROPLET ANALYSIS RESULTS")
        text_content.append("=" * 60)
        text_content.append("")
        
        # Add summary statistics
        text_content.append("SUMMARY STATISTICS:")
        text_content.append("-" * 30)
        text_content.append("")
        
        # Group 1 statistics
        text_content.append("Group 1 (Smaller Droplets/Satellites):")
        text_content.append(f"  Count: {len(group1_diameters)}")
        if group1_diameters:
            text_content.append(f"  Average Diameter: {np.mean(group1_diameters):.2f} px")
            text_content.append(f"  Min Diameter: {np.min(group1_diameters):.2f} px")
            text_content.append(f"  Max Diameter: {np.max(group1_diameters):.2f} px")
            text_content.append(f"  Standard Deviation: {np.std(group1_diameters):.2f} px")
        text_content.append("")
        
        # Group 2 statistics
        text_content.append("Group 2 (Larger Droplets):")
        text_content.append(f"  Count: {len(group2_diameters)}")
        if group2_diameters:
            text_content.append(f"  Average Diameter: {np.mean(group2_diameters):.2f} px")
            text_content.append(f"  Min Diameter: {np.min(group2_diameters):.2f} px")
            text_content.append(f"  Max Diameter: {np.max(group2_diameters):.2f} px")
            text_content.append(f"  Standard Deviation: {np.std(group2_diameters):.2f} px")
        text_content.append("")
        
        # Overall statistics
        total_count = len(group1_diameters) + len(group2_diameters)
        if total_count > 0:
            group1_percentage = (len(group1_diameters) / total_count) * 100
            group2_percentage = (len(group2_diameters) / total_count) * 100
            text_content.append("Overall Distribution:")
            text_content.append(f"  Total Droplets: {total_count}")
            text_content.append(f"  Group 1 Percentage: {group1_percentage:.1f}%")
            text_content.append(f"  Group 2 Percentage: {group2_percentage:.1f}%")
        text_content.append("")
        
        # Add raw data
        text_content.append("RAW DATA:")
        text_content.append("-" * 30)
        text_content.append("")
        
        # Group 1 raw data
        if group1_diameters:
            text_content.append("Group 1 Diameters (px):")
            for i, diameter in enumerate(group1_diameters, 1):
                text_content.append(f"  {i:3d}. {diameter:.2f}")
            text_content.append("")
        
        # Group 2 raw data
        if group2_diameters:
            text_content.append("Group 2 Diameters (px):")
            for i, diameter in enumerate(group2_diameters, 1):
                text_content.append(f"  {i:3d}. {diameter:.2f}")
            text_content.append("")
        
        # Add generation timestamp
        from datetime import datetime
        text_content.append("=" * 60)
        text_content.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        text_content.append("Analysis Mode: Satellite Droplet")
        text_content.append("=" * 60)
        
        # Join all content
        full_text = "\n".join(text_content)
        
        # Save to file
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(full_text)
        
        print(f"✅ Text file generated: {filename}")
        print(f"✅ File size: {len(full_text)} characters")
        
        # Display content
        print("\n📄 Generated text content:")
        print("-" * 60)
        print(full_text)
        print("-" * 60)
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_text_generation_directly()
    if success:
        print("\n🎉 Text generation works correctly!")
    else:
        print("\n❌ Text generation failed!")
