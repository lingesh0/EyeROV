#!/bin/bash
# EyeROV Interview Problems - Setup Script for Linux/Mac
# This script installs all required Python packages

echo ""
echo "==============================================================="
echo "  EyeROV Interview Problems - Setup Script"
echo "==============================================================="
echo ""

echo "Checking Python installation..."
python3 --version
if [ $? -ne 0 ]; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo ""
echo "Installing required packages..."
echo ""

pip3 install --upgrade pip
pip3 install pandas>=1.5.0
pip3 install matplotlib>=3.6.0
pip3 install opencv-python>=4.7.0
pip3 install numpy>=1.23.0
pip3 install tensorflow>=2.12.0
pip3 install scikit-learn>=1.2.0
pip3 install seaborn>=0.12.0

if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Failed to install some packages"
    echo "Please check your internet connection and try again"
    exit 1
fi

echo ""
echo "==============================================================="
echo "  Setup completed successfully!"
echo "==============================================================="
echo ""
echo "You can now run the problems:"
echo "  - Run all problems: python3 run_all_problems.py"
echo "  - Problem 1: cd problem_1_xyz_segmentation && python3 problem_1_solution.py"
echo "  - Problem 2: cd problem_2_image_enhancement && python3 problem_2_solution.py"
echo "  - Problem 3: cd problem_3_neural_network && python3 problem_3_solution.py"
echo ""
