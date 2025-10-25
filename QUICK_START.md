# 🚀 EyeROV Interview Problems - Quick Start Guide

## 📋 Table of Contents
1. [Setup Instructions](#setup-instructions)
2. [Running the Solutions](#running-the-solutions)
3. [Project Structure](#project-structure)
4. [Expected Outputs](#expected-outputs)
5. [Troubleshooting](#troubleshooting)

---

## 🔧 Setup Instructions

### Step 1: Install Python
Ensure you have Python 3.8 or higher installed:
```bash
python --version
```

### Step 2: Install Required Packages

**Option A: Automatic Setup (Recommended)**

**Windows:**
```cmd
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

**Option B: Manual Installation**
```bash
pip install -r requirements.txt
```

**Option C: Individual Packages**
```bash
pip install pandas matplotlib opencv-python numpy tensorflow scikit-learn seaborn
```

---

## ▶️ Running the Solutions

### Method 1: Run All Problems at Once (Recommended)
```bash
python run_all_problems.py
```
This will execute all three problems sequentially and generate a comprehensive report.

### Method 2: Run Individual Problems

#### Problem 1: XYZ Data Segmentation
```bash
cd problem_1_xyz_segmentation
python problem_1_solution.py
```

#### Problem 2: Image Enhancement & Denoising
```bash
cd problem_2_image_enhancement
python problem_2_solution.py
```

#### Problem 3: Neural Network Classifier
```bash
cd problem_3_neural_network
python problem_3_solution.py
```

---

## 📁 Project Structure

```
EyeROV/
│
├── 📄 README.md                          # Main documentation
├── 📄 QUICK_START.md                     # This file
├── 📄 SHORT_ANSWERS.md                   # Answers to short questions
├── 📄 requirements.txt                   # Python dependencies
├── 📄 setup.bat                          # Windows setup script
├── 📄 setup.sh                           # Linux/Mac setup script
├── 🐍 run_all_problems.py                # Master script
│
├── 📁 problem_1_xyz_segmentation/
│   ├── 🐍 problem_1_solution.py          # Main solution
│   ├── 📊 data.xyz                       # Input data
│   ├── 📄 segment_1.csv                  # Output ✓
│   ├── 📄 segment_2.csv                  # Output ✓
│   ├── 📄 segment_3.csv                  # Output ✓
│   └── 🖼️ xyz_segments.png               # Output ✓
│
├── 📁 problem_2_image_enhancement/
│   ├── 🐍 problem_2_solution.py          # Main solution
│   ├── 🐍 create_sample_image.py         # Helper script
│   ├── 🖼️ oculus.jpg                     # Input image
│   ├── 🖼️ enhanced_hist_eq.jpg           # Output ✓
│   ├── 🖼️ enhanced_clahe.jpg             # Output ✓
│   ├── 🖼️ denoise_gaussian.jpg           # Output ✓
│   ├── 🖼️ denoise_bilateral.jpg          # Output ✓
│   ├── 🖼️ denoise_median.jpg             # Output ✓
│   ├── 🖼️ denoise_nlm.jpg                # Output ✓
│   ├── 🖼️ image_enhancement_comparison.png  # Output ✓
│   └── 🖼️ before_after_comparison.png    # Output ✓
│
└── 📁 problem_3_neural_network/
    ├── 🐍 problem_3_solution.py          # Main solution
    ├── 🧠 integer_sign_classifier.h5     # Output ✓
    ├── 📁 integer_classifier_model/      # Output ✓
    ├── 🖼️ training_history.png           # Output ✓
    ├── 🖼️ decision_boundary.png          # Output ✓
    └── 🖼️ confusion_matrix.png           # Output ✓
```

---

## 📊 Expected Outputs

### Problem 1 Outputs:
- ✅ `segment_1.csv` - Data before 18:51:35.232
- ✅ `segment_2.csv` - Data between boundaries
- ✅ `segment_3.csv` - Data after 19:02:14.621
- ✅ `xyz_segments.png` - Visualization

### Problem 2 Outputs:
- ✅ `enhanced_hist_eq.jpg` - Histogram Equalization
- ✅ `enhanced_clahe.jpg` - CLAHE enhancement
- ✅ `denoise_gaussian.jpg` - Gaussian blur
- ✅ `denoise_bilateral.jpg` - Bilateral filter
- ✅ `denoise_median.jpg` - Median blur
- ✅ `denoise_nlm.jpg` - Non-Local Means
- ✅ `image_enhancement_comparison.png` - Side-by-side comparison
- ✅ `before_after_comparison.png` - Before/after view

### Problem 3 Outputs:
- ✅ `integer_sign_classifier.h5` - Trained Keras model
- ✅ `integer_classifier_model/` - SavedModel format
- ✅ `training_history.png` - Training metrics
- ✅ `decision_boundary.png` - Decision visualization
- ✅ `confusion_matrix.png` - Performance metrics

---

## 🐛 Troubleshooting

### Issue: Import errors (ModuleNotFoundError)
**Solution:** Install missing packages:
```bash
pip install [package_name]
```

### Issue: TensorFlow installation fails
**Solution:** Try installing a specific version:
```bash
pip install tensorflow==2.12.0
```

For Apple Silicon Macs:
```bash
pip install tensorflow-macos tensorflow-metal
```

### Issue: OpenCV import error
**Solution:**
```bash
pip uninstall opencv-python opencv-python-headless
pip install opencv-python
```

### Issue: "data.xyz not found" in Problem 1
**Solution:** Ensure you're running from the correct directory:
```bash
cd problem_1_xyz_segmentation
python problem_1_solution.py
```

### Issue: "oculus.jpg not found" in Problem 2
**Solution:** The script will automatically create a sample image. Or run:
```bash
cd problem_2_image_enhancement
python create_sample_image.py
```

### Issue: Out of memory during neural network training
**Solution:** Reduce batch size or use CPU:
```python
import os
os.environ['CUDA_VISIBLE_DEVICES'] = '-1'  # Force CPU
```

---

## ⚡ Quick Commands Reference

| Task | Command |
|------|---------|
| Setup | `python -m pip install -r requirements.txt` |
| Run all | `python run_all_problems.py` |
| Problem 1 | `cd problem_1_xyz_segmentation && python problem_1_solution.py` |
| Problem 2 | `cd problem_2_image_enhancement && python problem_2_solution.py` |
| Problem 3 | `cd problem_3_neural_network && python problem_3_solution.py` |
| Check outputs | `dir problem_*` (Windows) or `ls problem_*` (Linux/Mac) |

---

## 📚 Additional Resources

- **SHORT_ANSWERS.md** - Detailed answers to the 10 short questions
- **README.md** - Complete project documentation
- Individual solution files contain detailed comments and documentation

---

## 🎯 Success Criteria

After running the solutions, you should have:

✅ All CSV files for Problem 1  
✅ All enhanced/denoised images for Problem 2  
✅ Trained neural network model for Problem 3  
✅ All visualization plots  
✅ No error messages in console output  

---

## 📞 Support

If you encounter any issues:
1. Check the error message carefully
2. Verify all dependencies are installed
3. Ensure you're in the correct directory
4. Check Python version (should be 3.8+)
5. Review the troubleshooting section above

---

## ✅ Final Checklist

Before submission, verify:

- [ ] All required packages installed
- [ ] Problem 1 generates 3 CSV files + 1 visualization
- [ ] Problem 2 generates 6+ enhanced images + comparisons
- [ ] Problem 3 generates model files + 3 visualizations
- [ ] All scripts run without errors
- [ ] Output files are in correct folders

---

**Prepared for:** EyeROV Interview  
**Date:** October 25, 2025  
**Status:** ✅ Ready to Run

---

### 🚀 Quick Start (30 seconds)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run all problems
python run_all_problems.py

# 3. Check outputs
# All files will be generated in their respective problem folders!
```

**That's it! You're done! 🎉**
