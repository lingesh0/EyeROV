"""
Problem 1: XYZ Data Segmentation
Task: Read 'data.xyz' with timestamped XYZ data and segment at 18:51:35.232 and 19:02:14.621
Output: Three segments as separate CSV files
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

def segment_xyz_file(filepath='data.xyz'):
    """
    Segments XYZ data file based on timestamps.
    
    Args:
        filepath: Path to the .xyz data file
    """
    print("="*60)
    print("PROBLEM 1: XYZ Data Segmentation")
    print("="*60)
    
    # Read the XYZ file
    print(f"\nReading file: {filepath}")
    df = pd.read_csv(filepath, delim_whitespace=True, names=['timestamp','x','y','z'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    
    print(f"[OK] Loaded {len(df)} data points")
    print(f"\nTimestamp range:")
    print(f"  Start: {df['timestamp'].min()}")
    print(f"  End:   {df['timestamp'].max()}")
    
    # Define timestamp boundaries
    t1 = pd.to_datetime('18:51:35.232')
    t2 = pd.to_datetime('19:02:14.621')
    
    print(f"\nSegmentation boundaries:")
    print(f"  Boundary 1: {t1.time()}")
    print(f"  Boundary 2: {t2.time()}")
    
    # Segment the data
    seg1 = df[df['timestamp'] < t1]
    seg2 = df[(df['timestamp'] >= t1) & (df['timestamp'] <= t2)]
    seg3 = df[df['timestamp'] > t2]
    
    # Save segments to CSV
    seg1.to_csv('segment_1.csv', index=False)
    seg2.to_csv('segment_2.csv', index=False)
    seg3.to_csv('segment_3.csv', index=False)
    
    print(f"\nSegmentation Results:")
    print(f"  Segment 1: {len(seg1):3d} points -> segment_1.csv")
    print(f"  Segment 2: {len(seg2):3d} points -> segment_2.csv")
    print(f"  Segment 3: {len(seg3):3d} points -> segment_3.csv")
    print(f"  Total:     {len(seg1) + len(seg2) + len(seg3):3d} points")
    
    # Display sample data from each segment
    print(f"\nSample from Segment 1:")
    print(seg1.head(2).to_string(index=False))
    
    print(f"\nSample from Segment 2:")
    print(seg2.head(2).to_string(index=False))
    
    print(f"\nSample from Segment 3:")
    print(seg3.head(2).to_string(index=False))
    
    # Visualize the segments
    print(f"\nCreating visualization...")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Plot 1: X-Y scatter plot
    axes[0, 0].plot(seg1['x'], seg1['y'], 'r.', label='Segment 1', alpha=0.7, markersize=8)
    axes[0, 0].plot(seg2['x'], seg2['y'], 'g.', label='Segment 2', alpha=0.7, markersize=8)
    axes[0, 0].plot(seg3['x'], seg3['y'], 'b.', label='Segment 3', alpha=0.7, markersize=8)
    axes[0, 0].set_xlabel('X')
    axes[0, 0].set_ylabel('Y')
    axes[0, 0].set_title('XY Plane Visualization')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: X-Z scatter plot
    axes[0, 1].plot(seg1['x'], seg1['z'], 'r.', label='Segment 1', alpha=0.7, markersize=8)
    axes[0, 1].plot(seg2['x'], seg2['z'], 'g.', label='Segment 2', alpha=0.7, markersize=8)
    axes[0, 1].plot(seg3['x'], seg3['z'], 'b.', label='Segment 3', alpha=0.7, markersize=8)
    axes[0, 1].set_xlabel('X')
    axes[0, 1].set_ylabel('Z')
    axes[0, 1].set_title('XZ Plane Visualization')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Time series of X coordinate
    axes[1, 0].plot(seg1.index, seg1['x'], 'r-', label='Segment 1', linewidth=2)
    axes[1, 0].plot(seg2.index, seg2['x'], 'g-', label='Segment 2', linewidth=2)
    axes[1, 0].plot(seg3.index, seg3['x'], 'b-', label='Segment 3', linewidth=2)
    axes[1, 0].set_xlabel('Data Point Index')
    axes[1, 0].set_ylabel('X Coordinate')
    axes[1, 0].set_title('X Coordinate Time Series')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Segment size comparison
    segments = ['Segment 1', 'Segment 2', 'Segment 3']
    sizes = [len(seg1), len(seg2), len(seg3)]
    colors = ['red', 'green', 'blue']
    axes[1, 1].bar(segments, sizes, color=colors, alpha=0.7)
    axes[1, 1].set_ylabel('Number of Points')
    axes[1, 1].set_title('Segment Size Comparison')
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    for i, v in enumerate(sizes):
        axes[1, 1].text(i, v + 0.5, str(v), ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('xyz_segments.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"[OK] Visualization saved as: xyz_segments.png")
    
    print("\n" + "="*60)
    print("[OK] Problem 1 Completed Successfully!")
    print("="*60)
    
    return seg1, seg2, seg3


if __name__ == "__main__":
    # Check if data file exists
    if not os.path.exists('data.xyz'):
        print("[ERROR] Error: 'data.xyz' file not found!")
        print("Please ensure the data.xyz file is in the same directory.")
    else:
        segment_xyz_file()
