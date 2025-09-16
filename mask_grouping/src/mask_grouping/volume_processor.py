#!/usr/bin/env python3
"""Volume prediction processor for SAM mask analysis with intensity-based filtering."""

import numpy as np
import cv2
from typing import List, Dict, Tuple, Any
from .utils import convert_numpy_types


class VolumeProcessor:
    """
    Volume prediction processor with configurable SAM model and intensity-based filtering.
    """
    
    def __init__(self, mask_generator, model_type='vit_h', crop_n_layers=3):
        """
        Initialize the volume processor.
        
        Args:
            mask_generator: SAM mask generator
            model_type: SAM model type ('vit_b', 'vit_l', 'vit_h')
            crop_n_layers: Number of crop layers for SAM
        """
        self.mask_generator = mask_generator
        self.model_type = model_type
        self.crop_n_layers = crop_n_layers
        
        # Configuration parameters
        self.min_circularity = 0.53
        self.max_blob_distance = 50
        self.intensity_threshold = 128  # Default intensity threshold for filtering
        
        # Processing statistics
        self.processing_stats = {
            'removed_edge': 0,
            'removed_circularity': 0,
            'removed_multi_blob': 0,
            'removed_duplicates': 0
        }
    
    def process_image_array(self, image: np.ndarray, intensity_threshold: float = None) -> Dict[str, Any]:
        """
        Process image array and return volume prediction results with intensity filtering.
        
        Args:
            image: Input image as numpy array (RGB)
            intensity_threshold: Threshold for intensity-based filtering (0-255)
            
        Returns:
            Dictionary containing processing results
        """
        print(f"🔬 Volume Prediction Mode: Processing image {image.shape}")
        print(f"📊 Model: {self.model_type}, Crop layers: {self.crop_n_layers}")
        
        if intensity_threshold is not None:
            self.intensity_threshold = intensity_threshold
            
        # Reset processing stats
        self.processing_stats = {
            'removed_edge': 0,
            'removed_circularity': 0,
            'removed_multi_blob': 0,
            'removed_duplicates': 0
        }
        
        # Step 1: Generate masks with SAM
        print("🎯 Generating masks with SAM...")
        masks = self.mask_generator.generate(image)
        total_masks = len(masks)
        print(f"Generated {total_masks} masks")
        
        # Step 2: Add intensity information to all masks
        print("💡 Calculating intensity for all masks...")
        all_masks = self._add_intensity_to_masks(masks, image)
        
        # Step 3: Apply basic filtering (edge, circularity, multi-blob)
        print("🔍 Applying basic filters...")
        filtered_masks = self._apply_basic_filters(all_masks, image)
        filtered_count = len(filtered_masks)
        print(f"After basic filtering: {filtered_count} masks")
        
        # Step 4: Remove duplicate masks
        print("🔄 Removing duplicate masks...")
        final_masks = self._remove_duplicates(filtered_masks)
        final_count = len(final_masks)
        print(f"After duplicate removal: {final_count} masks")
        
        # Step 5: Apply intensity-based filtering to separate into two groups
        print(f"🌈 Applying intensity filtering (threshold: {self.intensity_threshold})...")
        group1_masks, group2_masks = self._filter_by_intensity(final_masks, self.intensity_threshold)
        
        print(f"Group 1 (Low intensity, < {self.intensity_threshold}): {len(group1_masks)} masks")
        print(f"Group 2 (High intensity, >= {self.intensity_threshold}): {len(group2_masks)} masks")
        
        # Step 6: Calculate comprehensive statistics
        statistics = self._calculate_statistics(final_masks)
        group1_stats = self._calculate_group_statistics(group1_masks, "Group 1 (Low Intensity)")
        group2_stats = self._calculate_group_statistics(group2_masks, "Group 2 (High Intensity)")
        
        return {
            'total_masks': total_masks,
            'filtered_masks': filtered_count,
            'final_masks': final_masks,
            'group1_masks': group1_masks,
            'group2_masks': group2_masks,
            'statistics': statistics,
            'group1_statistics': group1_stats,
            'group2_statistics': group2_stats,
            'processing_details': convert_numpy_types(self.processing_stats),
            'intensity_threshold': self.intensity_threshold,
            'configuration': {
                'model_type': self.model_type,
                'crop_n_layers': self.crop_n_layers,
                'min_circularity': self.min_circularity,
                'max_blob_distance': self.max_blob_distance,
                'intensity_threshold': self.intensity_threshold
            }
        }
    
    def process_image_array_without_intensity_filtering(self, image: np.ndarray) -> Dict[str, Any]:
        """
        Process image array without intensity-based filtering for initial analysis.
        
        Args:
            image: Input image as numpy array (RGB)
            
        Returns:
            Dictionary containing processing results with all masks and intensity information
        """
        print(f"🔬 Volume Prediction Mode (Initial): Processing image {image.shape}")
        print(f"📊 Model: {self.model_type}, Crop layers: {self.crop_n_layers}")
        
        # Reset processing stats
        self.processing_stats = {
            'removed_edge': 0,
            'removed_circularity': 0,
            'removed_multi_blob': 0,
            'removed_duplicates': 0
        }
        
        # Step 1: Generate masks with SAM
        print("🎯 Generating masks with SAM...")
        masks = self.mask_generator.generate(image)
        total_masks = len(masks)
        print(f"Generated {total_masks} masks")
        
        # Step 2: Add intensity information to all masks
        print("💡 Calculating intensity for all masks...")
        all_masks = self._add_intensity_to_masks(masks, image)
        
        # Step 3: Apply basic filtering (edge, circularity, multi-blob)
        print("🔍 Applying basic filters...")
        filtered_masks = self._apply_basic_filters(all_masks, image)
        filtered_count = len(filtered_masks)
        print(f"After basic filtering: {filtered_count} masks")
        
        # Step 4: Remove duplicate masks
        print("🔄 Removing duplicate masks...")
        final_masks = self._remove_duplicates(filtered_masks)
        final_count = len(final_masks)
        print(f"After duplicate removal: {final_count} masks")
        
        # Step 5: Calculate comprehensive statistics (without grouping)
        statistics = self._calculate_statistics(final_masks)
        
        # Calculate intensity range for frontend slider
        intensities = [mask.get('intensity', 0) for mask in final_masks]
        if intensities:
            statistics['min_intensity'] = min(intensities)
            statistics['max_intensity'] = max(intensities)
        else:
            statistics['min_intensity'] = 0
            statistics['max_intensity'] = 255
        
        result = {
            'total_masks': total_masks,
            'filtered_masks': final_masks,  # All filtered masks with intensity info
            'statistics': statistics,
            'processing_details': {
                'removed_edge': self.processing_stats['removed_edge'],
                'removed_circularity': self.processing_stats['removed_circularity'],
                'removed_multi_blob': self.processing_stats['removed_multi_blob'],
                'removed_duplicates': self.processing_stats['removed_duplicates'],
                'final_mask_count': final_count,
                'model_type': self.model_type,
                'crop_n_layers': self.crop_n_layers
            }
        }
        
        print(f"✅ Initial processing complete: {final_count} masks with intensity information")
        return result
    
    def _add_intensity_to_masks(self, masks: List[Dict], image: np.ndarray) -> List[Dict]:
        """Add intensity information to all masks."""
        all_masks = []
        
        for mask_data in masks:
            # Calculate intensity for this mask
            intensity = self._calculate_mask_intensity(mask_data['segmentation'], image)
            
            # Create mask dictionary with all necessary information
            mask_dict = {
                'segmentation': mask_data['segmentation'],
                'area': int(mask_data['area']),
                'bbox': [int(x) for x in mask_data['bbox']],  # [x, y, width, height]
                'predicted_iou': float(mask_data['predicted_iou']),
                'point_coords': mask_data['point_coords'],
                'stability_score': float(mask_data['stability_score']),
                'crop_box': mask_data['crop_box'],
                'intensity': float(intensity)
            }
            
            all_masks.append(mask_dict)
        
        return all_masks
    
    def _calculate_mask_intensity(self, mask: np.ndarray, image: np.ndarray) -> float:
        """
        Calculate the average intensity within a mask region.
        
        Args:
            mask: Binary mask (2D numpy array)
            image: Original RGB image (3D numpy array)
            
        Returns:
            Average intensity within the mask region (0-255)
        """
        if mask is None or image is None:
            return 0.0
            
        # Convert image to grayscale if it's RGB to get intensity
        if len(image.shape) == 3:
            # Convert RGB to grayscale using standard weights
            grayscale_image = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            grayscale_image = image.copy()
        
        # Ensure mask is boolean
        if mask.dtype != bool:
            mask = mask.astype(bool)
        
        # Extract pixels within the mask
        masked_pixels = grayscale_image[mask]
        
        if len(masked_pixels) == 0:
            return 0.0
        
        # Calculate average intensity
        avg_intensity = np.mean(masked_pixels)
        
        # Ensure intensity is in 0-255 range
        if avg_intensity <= 1.0 and grayscale_image.max() <= 1.0:
            avg_intensity = avg_intensity * 255.0
            
        return float(avg_intensity)
    
    def _apply_basic_filters(self, masks: List[Dict], image: np.ndarray) -> List[Dict]:
        """Apply basic filtering (edge proximity, circularity, multi-blob detection)."""
        filtered_masks = []
        height, width = image.shape[:2]
        
        for mask_data in masks:
            # Check edge proximity
            if self._is_near_edge(mask_data, width, height):
                self.processing_stats['removed_edge'] += 1
                continue
                
            # Check circularity
            circularity = self._calculate_circularity(mask_data)
            if circularity < self.min_circularity:
                self.processing_stats['removed_circularity'] += 1
                continue
                
            # Check for multi-blob
            if self._is_multi_blob(mask_data):
                self.processing_stats['removed_multi_blob'] += 1
                continue
            
            # Add circularity to mask data
            mask_data['circularity'] = circularity
            filtered_masks.append(mask_data)
        
        return filtered_masks
    
    def _is_near_edge(self, mask_data: Dict, width: int, height: int, edge_threshold: int = 5) -> bool:
        """Check if mask is near image edge."""
        bbox = mask_data['bbox']
        x, y, w, h = bbox
        
        return (x < edge_threshold or 
                y < edge_threshold or 
                x + w > width - edge_threshold or 
                y + h > height - edge_threshold)
    
    def _calculate_circularity(self, mask_data: Dict) -> float:
        """Calculate circularity of a mask."""
        area = mask_data['area']
        
        # Find contours to calculate perimeter
        mask = mask_data['segmentation'].astype(np.uint8)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return 0.0
        
        # Use the largest contour
        largest_contour = max(contours, key=cv2.contourArea)
        perimeter = cv2.arcLength(largest_contour, True)
        
        if perimeter == 0:
            return 0.0
        
        # Circularity = 4π * area / perimeter²
        circularity = (4 * np.pi * area) / (perimeter * perimeter)
        return min(circularity, 1.0)  # Cap at 1.0
    
    def _is_multi_blob(self, mask_data: Dict) -> bool:
        """Check if mask contains multiple disconnected blobs."""
        mask = mask_data['segmentation'].astype(np.uint8)
        
        # Find connected components
        num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(mask, connectivity=8)
        
        # num_labels includes background (label 0), so subtract 1
        num_components = num_labels - 1
        
        if num_components <= 1:
            return False
        
        # Check if components are far apart (multi-blob detection)
        if num_components > 1:
            component_centroids = centroids[1:]  # Exclude background centroid
            
            # Calculate distances between centroids
            for i in range(len(component_centroids)):
                for j in range(i + 1, len(component_centroids)):
                    distance = np.linalg.norm(component_centroids[i] - component_centroids[j])
                    if distance > self.max_blob_distance:
                        return True
        
        return False
    
    def _remove_duplicates(self, masks: List[Dict], overlap_threshold: float = 0.2) -> List[Dict]:
        """Remove duplicate masks based on overlap."""
        if len(masks) <= 1:
            return masks
        
        # Sort masks by area (descending) to keep larger masks
        masks = sorted(masks, key=lambda x: x['area'], reverse=True)
        
        final_masks = []
        
        for current_mask in masks:
            is_duplicate = False
            
            for existing_mask in final_masks:
                overlap_ratio = self._calculate_mask_overlap(current_mask, existing_mask)
                if overlap_ratio > overlap_threshold:
                    is_duplicate = True
                    self.processing_stats['removed_duplicates'] += 1
                    break
            
            if not is_duplicate:
                final_masks.append(current_mask)
        
        return final_masks
    
    def _calculate_mask_overlap(self, mask1: Dict, mask2: Dict) -> float:
        """Calculate overlap ratio between two masks."""
        seg1 = mask1['segmentation']
        seg2 = mask2['segmentation']
        
        # Calculate intersection and union
        intersection = np.logical_and(seg1, seg2)
        union = np.logical_or(seg1, seg2)
        
        intersection_area = np.sum(intersection)
        union_area = np.sum(union)
        
        if union_area == 0:
            return 0.0
        
        return intersection_area / union_area
    
    def _filter_by_intensity(self, masks: List[Dict], intensity_threshold: float) -> Tuple[List[Dict], List[Dict]]:
        """
        Filter masks into two groups based on intensity threshold.
        
        Args:
            masks: List of mask dictionaries with intensity information
            intensity_threshold: Threshold for separating groups (0-255)
            
        Returns:
            Tuple of (group1_masks, group2_masks) where:
            - group1_masks: masks with intensity < threshold (low intensity)
            - group2_masks: masks with intensity >= threshold (high intensity)
        """
        group1_masks = []  # Low intensity
        group2_masks = []  # High intensity
        
        for mask in masks:
            intensity = mask.get('intensity', 0)
            
            if intensity < intensity_threshold:
                # Add group identifier for visualization
                mask_copy = mask.copy()
                mask_copy['group'] = 1
                group1_masks.append(mask_copy)
            else:
                # Add group identifier for visualization
                mask_copy = mask.copy()
                mask_copy['group'] = 2
                group2_masks.append(mask_copy)
        
        return group1_masks, group2_masks
    
    def _calculate_statistics(self, masks: List[Dict]) -> Dict[str, Any]:
        """Calculate comprehensive statistics for all masks."""
        if not masks:
            return {
                'mask_count': 0,
                'average_diameter': 0.0,
                'diameter_std': 0.0,
                'min_diameter': 0.0,
                'max_diameter': 0.0,
                'total_area': 0,
                'average_area': 0.0,
                'average_intensity': 0.0,
                'intensity_std': 0.0,
                'min_intensity': 0.0,
                'max_intensity': 0.0,
                'diameter_distribution': {'min': 0.0, 'max': 0.0}
            }
        
        # Extract measurements
        areas = [mask['area'] for mask in masks]
        diameters = [2 * np.sqrt(area / np.pi) for area in areas]
        intensities = [mask.get('intensity', 0) for mask in masks]
        
        return {
            'mask_count': len(masks),
            'average_diameter': float(np.mean(diameters)),
            'diameter_std': float(np.std(diameters)),
            'min_diameter': float(np.min(diameters)),
            'max_diameter': float(np.max(diameters)),
            'total_area': int(np.sum(areas)),
            'average_area': float(np.mean(areas)),
            'average_intensity': float(np.mean(intensities)),
            'intensity_std': float(np.std(intensities)),
            'min_intensity': float(np.min(intensities)),
            'max_intensity': float(np.max(intensities)),
            'diameter_distribution': {
                'min': float(np.min(diameters)),
                'max': float(np.max(diameters))
            }
        }
    
    def _calculate_group_statistics(self, masks: List[Dict], group_name: str) -> Dict[str, Any]:
        """Calculate statistics for a specific group."""
        stats = self._calculate_statistics(masks)
        stats['group_name'] = group_name
        stats['count'] = len(masks)
        
        return stats
    
    def create_volume_visualization(self, image: np.ndarray, group1_masks: List[Dict], 
                                  group2_masks: List[Dict], results_folder: str) -> str:
        """
        Create volume prediction visualization with two-color mask overlay.
        
        Args:
            image: Original image
            group1_masks: Low intensity masks (RED)
            group2_masks: High intensity masks (BLUE)
            results_folder: Directory to save results
            
        Returns:
            Path to the generated visualization image
        """
        import os
        from datetime import datetime
        
        # Create a copy of the original image
        viz_image = image.copy()
        
        # Define colors for the two groups
        group1_color = (255, 0, 0)    # RED for low intensity
        group2_color = (0, 0, 255)    # BLUE for high intensity
        
        # Draw group 1 masks (RED)
        for mask_data in group1_masks:
            bbox = mask_data['bbox']
            x, y, w, h = bbox
            
            # Draw bounding box
            cv2.rectangle(viz_image, (x, y), (x + w, y + h), group1_color, 2)
            
            # Add intensity text
            intensity = mask_data.get('intensity', 0)
            text = f"I:{intensity:.1f}"
            cv2.putText(viz_image, text, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 
                       0.4, group1_color, 1, cv2.LINE_AA)
        
        # Draw group 2 masks (BLUE)
        for mask_data in group2_masks:
            bbox = mask_data['bbox']
            x, y, w, h = bbox
            
            # Draw bounding box
            cv2.rectangle(viz_image, (x, y), (x + w, y + h), group2_color, 2)
            
            # Add intensity text
            intensity = mask_data.get('intensity', 0)
            text = f"I:{intensity:.1f}"
            cv2.putText(viz_image, text, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 
                       0.4, group2_color, 1, cv2.LINE_AA)
        
        # Add legend
        legend_y = 30
        cv2.rectangle(viz_image, (10, legend_y - 20), (300, legend_y + 40), (255, 255, 255), -1)
        cv2.rectangle(viz_image, (10, legend_y - 20), (300, legend_y + 40), (0, 0, 0), 2)
        
        cv2.putText(viz_image, "Volume Prediction Mode", (15, legend_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2, cv2.LINE_AA)
        cv2.putText(viz_image, f"RED: Low Intensity ({len(group1_masks)} masks)", 
                   (15, legend_y + 15), cv2.FONT_HERSHEY_SIMPLEX, 0.4, group1_color, 1, cv2.LINE_AA)
        cv2.putText(viz_image, f"BLUE: High Intensity ({len(group2_masks)} masks)", 
                   (15, legend_y + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.4, group2_color, 1, cv2.LINE_AA)
        
        # Save visualization
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"volume_prediction_{timestamp}.png"
        output_path = os.path.join(results_folder, output_filename)
        
        # Convert RGB to BGR for OpenCV
        viz_image_bgr = cv2.cvtColor(viz_image, cv2.COLOR_RGB2BGR)
        cv2.imwrite(output_path, viz_image_bgr)
        
        print(f"💾 Volume visualization saved: {output_path}")
        return output_path
    
    def create_simple_visualization(self, image: np.ndarray, masks: List[Dict], results_folder: str) -> str:
        """
        Create simple visualization without intensity grouping for initial analysis.
        
        Args:
            image: Original image
            masks: All filtered masks
            results_folder: Directory to save results
            
        Returns:
            Path to the generated visualization image
        """
        import os
        from datetime import datetime
        
        # Create a copy of the original image
        viz_image = image.copy()
        
        # Define neutral color for all masks
        mask_color = (0, 255, 0)    # GREEN for all masks initially
        
        # Draw all masks with uniform color
        for mask_data in masks:
            bbox = mask_data['bbox']
            x, y, w, h = bbox
            
            # Draw bounding box
            cv2.rectangle(viz_image, (x, y), (x + w, y + h), mask_color, 2)
            
            # Add intensity text for user reference
            intensity = mask_data.get('intensity', 0)
            text = f"I:{intensity:.1f}"
            cv2.putText(viz_image, text, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 
                       0.4, mask_color, 1, cv2.LINE_AA)
        
        # Save visualization
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"volume_prediction_initial_{timestamp}.png"
        output_path = os.path.join(results_folder, output_filename)
        
        # Convert RGB to BGR for OpenCV
        viz_image_bgr = cv2.cvtColor(viz_image, cv2.COLOR_RGB2BGR)
        cv2.imwrite(output_path, viz_image_bgr)
        
        print(f"💾 Initial volume visualization saved: {output_path}")
        return output_path
