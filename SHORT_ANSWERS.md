# Short Answer Questions - EyeROV Interview

## 1. What Does if __name__ == "__main__" Do in Python?
**Answer:** This idiom checks if the Python script is being run as the main program or being imported as a module. When a script is executed directly, Python sets the special variable `__name__` to `"__main__"`. This allows you to write code that only runs when the script is executed directly, not when it's imported elsewhere.

Example:
```python
def main():
    print("Running as main program")

if __name__ == "__main__":
    main()  # Only runs if script is executed directly
```

---

## 2. What is confusion matrix? How does the model behave if True-Negatives are high?
**Answer:** A confusion matrix is a table that visualizes the performance of a classification model by showing actual vs predicted classes.

Structure:
```
                Predicted Negative    Predicted Positive
Actual Negative      TN                    FP
Actual Positive      FN                    TP
```

**If True-Negatives (TN) are high:**
- The model correctly identifies most negative cases
- Indicates good specificity (ability to identify negative cases)
- However, need to also check False Negatives (FN) to ensure balanced performance
- High TN alone doesn't mean good overall accuracy - need to check all four quadrants

---

## 3. How does camera calibration help in underwater 3D reconstruction?
**Answer:** Camera calibration is crucial for underwater 3D reconstruction because:

1. **Corrects Lens Distortion:** Water magnifies images and introduces radial distortion. Calibration parameters help correct this.

2. **Accurate Measurements:** Provides intrinsic parameters (focal length, principal point, distortion coefficients) needed for accurate depth/distance measurements.

3. **Stereo Vision:** For multi-camera setups, calibration provides extrinsic parameters (rotation, translation) for triangulation.

4. **Refraction Compensation:** Water-air interface causes refraction. Calibration models help compensate for this effect.

5. **Structure from Motion:** Essential for accurate 3D point cloud generation and surface reconstruction.

Without proper calibration, reconstructed 3D models would have incorrect scales, shapes, and distances.

---

## 4. What is a sigmoid function and how does it help in neural networks?
**Answer:** The sigmoid function is an activation function defined as:

$$\sigma(x) = \frac{1}{1 + e^{-x}}$$

**Properties:**
- Output range: (0, 1)
- S-shaped curve
- Differentiable everywhere

**How it helps in neural networks:**

1. **Non-linearity:** Introduces non-linear transformations, allowing networks to learn complex patterns

2. **Probability Interpretation:** Output in [0,1] range can be interpreted as probability (useful for binary classification)

3. **Gradient-based Learning:** Smooth derivative enables backpropagation:
   $$\sigma'(x) = \sigma(x)(1 - \sigma(x))$$

4. **Binary Classification:** Perfect for output layer in binary classification problems

**Limitations:** Can cause vanishing gradient problem in deep networks (modern alternatives: ReLU, LeakyReLU)

---

## 5. What is unsupervised learning? Are object detection algorithms supervised or unsupervised?
**Answer:**

**Unsupervised Learning:** Machine learning where the model learns patterns from unlabeled data without explicit target outputs. The algorithm finds hidden structures, patterns, or relationships in the input data.

Examples:
- Clustering (K-means, DBSCAN)
- Dimensionality reduction (PCA, t-SNE)
- Anomaly detection
- Association rules

**Object Detection Algorithms:**
Most object detection algorithms (YOLO, R-CNN, SSD, Faster R-CNN) are **SUPERVISED** because:
- Require labeled training data (bounding boxes + class labels)
- Learn from annotated examples
- Trained using ground truth annotations

However, recent research explores **semi-supervised** and **self-supervised** approaches for object detection with limited labels.

---

## 6. What is logistic regression?
**Answer:** Logistic regression is a statistical method for binary classification that predicts the probability of an instance belonging to a particular class.

**Key Characteristics:**

1. **Model:** 
   $$P(Y=1|X) = \frac{1}{1 + e^{-(\beta_0 + \beta_1X_1 + ... + \beta_nX_n)}}$$

2. **Output:** Probability between 0 and 1

3. **Decision Boundary:** Linear in feature space

4. **Training:** Maximum likelihood estimation using gradient descent

5. **Loss Function:** Binary cross-entropy (log loss)

**Despite the name "regression," it's used for classification!**

Applications:
- Spam detection
- Medical diagnosis
- Credit scoring
- Customer churn prediction

Can be extended to multi-class classification using one-vs-rest or softmax.

---

## 7. What is underfitting and overfitting?
**Answer:**

### Underfitting (High Bias)
- **Definition:** Model is too simple to capture the underlying pattern in data
- **Symptoms:** 
  - Poor performance on both training AND test data
  - High training error, high validation error
- **Causes:** Model complexity too low, insufficient features, over-regularization
- **Solutions:** Increase model complexity, add features, reduce regularization

### Overfitting (High Variance)
- **Definition:** Model learns training data too well, including noise and outliers
- **Symptoms:** 
  - Excellent training performance but poor test performance
  - Low training error, high validation error
- **Causes:** Model too complex, too many parameters, insufficient training data
- **Solutions:** 
  - More training data
  - Regularization (L1/L2)
  - Dropout
  - Cross-validation
  - Early stopping
  - Feature selection

**Goal:** Find the right balance (optimal model complexity) for good generalization.

---

## 8. What is cross-validation?
**Answer:** Cross-validation is a resampling technique used to evaluate machine learning models and assess how they generalize to independent datasets.

### K-Fold Cross-Validation (Most Common):
1. Split data into K equal folds
2. Train on K-1 folds, validate on the remaining fold
3. Repeat K times, each time using a different fold for validation
4. Average the K results to get overall performance

**Example (5-Fold):**
```
Iteration 1: [Test][Train][Train][Train][Train]
Iteration 2: [Train][Test][Train][Train][Train]
Iteration 3: [Train][Train][Test][Train][Train]
Iteration 4: [Train][Train][Train][Test][Train]
Iteration 5: [Train][Train][Train][Train][Test]
```

**Benefits:**
- Better use of limited data
- More reliable performance estimate
- Reduces overfitting to specific train/test split
- Helps in hyperparameter tuning

**Variants:**
- Stratified K-Fold (maintains class distribution)
- Leave-One-Out (K = dataset size)
- Time Series Split (for temporal data)

---

## 9. What is Secure Shell Protocol?
**Answer:** SSH (Secure Shell Protocol) is a cryptographic network protocol for secure communication over unsecured networks.

**Key Features:**

1. **Encrypted Communication:** All data (including passwords) is encrypted

2. **Authentication:** 
   - Password-based
   - Public key-based (more secure)

3. **Common Uses:**
   - Remote server login and command execution
   - Secure file transfer (SCP, SFTP)
   - Port forwarding/tunneling
   - Remote desktop forwarding (X11)

4. **Standard Port:** TCP port 22

5. **Architecture:**
   - Client-Server model
   - Uses asymmetric cryptography for initial handshake
   - Symmetric encryption for data transfer

**Example Usage:**
```bash
ssh username@hostname
ssh -i private_key.pem user@server.com
scp file.txt user@server:/path/
```

**Advantages over Telnet/FTP:** Encryption, integrity checking, authentication

---

## 10. What is the difference between GNU and CMake?
**Answer:**

### GNU
- **Type:** Collection of free software tools and utilities
- **Components:** 
  - GNU Compiler Collection (GCC) - compilers for C, C++, etc.
  - GNU Make - build automation tool
  - GNU Coreutils - basic file/shell utilities
  - GNU Bash - shell
- **Purpose:** Provides fundamental tools for software development on Unix-like systems
- **Build System:** GNU Make uses Makefiles directly

### CMake
- **Type:** Cross-platform build system generator
- **Purpose:** Generates native build files (Makefiles, Visual Studio projects, Xcode projects, etc.)
- **Workflow:**
  1. Write `CMakeLists.txt` (platform-independent)
  2. CMake generates platform-specific build files
  3. Use native build tool to compile
- **Advantages:** 
  - Cross-platform compatibility
  - Higher-level abstraction than Makefiles
  - Automatic dependency detection
  - Out-of-source builds

**Relationship:**
CMake often generates Makefiles that use GNU Make and GCC to actually compile code.

**Example:**
```cmake
# CMakeLists.txt
cmake_minimum_required(VERSION 3.10)
project(MyProject)
add_executable(myapp main.cpp)
```

```bash
mkdir build && cd build
cmake ..        # Generate Makefiles
make           # Use GNU Make to compile
```

---

**Prepared for:** EyeROV Interview  
**Date:** October 25, 2025
