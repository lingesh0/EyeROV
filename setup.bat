@echo off
REM EyeROV Interview Problems - Setup Script for Windows
REM This script installs all required Python packages

echo.
echo ===============================================================
echo   EyeROV Interview Problems - Setup Script
echo ===============================================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo.
echo Installing required packages...
echo.

pip install --upgrade pip
pip install pandas>=1.5.0
pip install matplotlib>=3.6.0
pip install opencv-python>=4.7.0
pip install numpy>=1.23.0
pip install tensorflow>=2.12.0
pip install scikit-learn>=1.2.0
pip install seaborn>=0.12.0

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install some packages
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo.
echo ===============================================================
echo   Setup completed successfully!
echo ===============================================================
echo.
echo You can now run the problems:
echo   - Run all problems: python run_all_problems.py
echo   - Problem 1: cd problem_1_xyz_segmentation ^&^& python problem_1_solution.py
echo   - Problem 2: cd problem_2_image_enhancement ^&^& python problem_2_solution.py
echo   - Problem 3: cd problem_3_neural_network ^&^& python problem_3_solution.py
echo.

pause
