# EyeROV Interview Problems - Solutions

This repository contains solutions to the three EyeROV interview problems.

## 📁 Project Structure

```
EyeROV/
├── problem_1_xyz_segmentation/
│   ├── data.xyz                    # Input data file
│   ├── problem_1_solution.py       # Solution script
│   ├── segment_1.csv               # Output: First segment
│   ├── segment_2.csv               # Output: Second segment
│   ├── segment_3.csv               # Output: Third segment
│   └── xyz_segments.png            # Output: Visualization
│
├── problem_2_image_enhancement/
│   ├── oculus.jpg                  # Input image
│   ├── problem_2_solution.py       # Solution script
│   ├── create_sample_image.py      # Helper to create sample image
│   ├── enhanced_*.jpg              # Output: Enhanced images
│   ├── denoise_*.jpg               # Output: Denoised images
│   └── image_enhancement_comparison.png  # Output: Comparison
│
├── problem_3_neural_network/
│   ├── problem_3_solution.py       # Solution script
│   ├── integer_sign_classifier.h5  # Output: Trained model
│   ├── training_history.png        # Output: Training plots
│   └── decision_boundary.png       # Output: Visualization
│
├── eyerov_solution.py              # Master script (runs all problems)
└── README.md                       # This file
```

## 🚀 Quick Start

### Prerequisites

Install required Python packages:

```bash
pip install pandas matplotlib opencv-python numpy tensorflow scikit-learn seaborn
```

### Running Individual Problems

#### Problem 1: XYZ Data Segmentation
```bash
cd problem_1_xyz_segmentation
python problem_1_solution.py
```

**Input:** `data.xyz` (timestamped XYZ data)  
**Output:** 
- `segment_1.csv` - Data before 18:51:35.232
- `segment_2.csv` - Data between 18:51:35.232 and 19:02:14.621
- `segment_3.csv` - Data after 19:02:14.621
- `xyz_segments.png` - Visualization of all segments

#### Problem 2: Image Enhancement & Denoising
```bash
cd problem_2_image_enhancement
python problem_2_solution.py
```

**Input:** `oculus.jpg` (image file)  
**Output:** 
- Enhanced images using various algorithms
- Comparison visualization
- Before/after comparison

**Algorithms Applied:**
- Histogram Equalization
- CLAHE (Contrast Limited Adaptive Histogram Equalization)
- Gaussian Blur
- Bilateral Filter
- Median Blur
- Non-Local Means Denoising

#### Problem 3: Neural Network Classifier
```bash
cd problem_3_neural_network
python problem_3_solution.py
```

**Task:** Train a neural network to classify positive vs negative integers  
**Output:** 
- `integer_sign_classifier.h5` - Trained model
- `training_history.png` - Training metrics
- `decision_boundary.png` - Decision boundary visualization
- `confusion_matrix.png` - Performance metrics

### Running All Problems Together

```bash
python eyerov_solution.py
```

This will execute all three problems sequentially and organize outputs in their respective folders.

## 📊 Problem Descriptions

### Problem 1: XYZ Data Segmentation
Read the file 'data.xyz' which has xyz data with respect to different timestamps. Segment at 18:51:35.232 and 19:02:14.621 and give the output as three segments.

### Problem 2: Image Enhancement & Denoising
Read the image 'oculus.jpg' and try different algorithms for enhancing and denoising and compare the results.

### Problem 3: Neural Network Classifier
Create a simple neural network which can predict positive and negative integers using TensorFlow, PyTorch, or any library.

## 🛠️ Technical Details

### Technologies Used
- **Python 3.x**
- **pandas** - Data manipulation
- **matplotlib** - Visualization
- **OpenCV (cv2)** - Image processing
- **NumPy** - Numerical operations
- **TensorFlow/Keras** - Neural network
- **scikit-learn** - ML utilities
- **seaborn** - Statistical visualization

### Key Features
- ✅ Modular, well-commented code
- ✅ Comprehensive visualizations
- ✅ Detailed output reports
- ✅ Error handling
- ✅ Professional documentation

## 📝 Notes

- Each problem is self-contained in its own directory
- Sample data files are included for testing
- All scripts include detailed console output
- Visualizations are saved as high-resolution PNG files

## 👤 Author

Solution prepared for EyeROV Interview  
Date: October 25, 2025

---

**Need help?** Check individual Python files for detailed comments and documentation.
