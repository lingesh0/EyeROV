"""
Problem 2: Image Enhancement & Denoising
Task: Read 'oculus.jpg' and try different algorithms for enhancing and denoising
Compare: Histogram Equalization, CLAHE, Gaussian Blur, Bilateral Filter, etc.
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

def single_scale_retinex(img, sigma):
    """Single Scale Retinex algorithm"""
    return np.log10(img + 1.0) - np.log10(cv2.GaussianBlur(img, (0, 0), sigma) + 1.0)

def multi_scale_retinex(img, sigma_list=[15, 80, 250]):
    """
    Multi-Scale Retinex (MSR) algorithm
    Mimics human eye perception - excellent for underwater/low-light images
    """
    retinex = np.zeros_like(img, dtype=np.float64)
    for sigma in sigma_list:
        retinex += single_scale_retinex(img, sigma)
    retinex = retinex / len(sigma_list)
    return retinex

def enhance_and_denoise_image(filepath='oculus.jpg'):
    """
    Apply various enhancement and denoising techniques to an image.
    
    Args:
        filepath: Path to the input image
    """
    print("="*60)
    print("PROBLEM 2: Image Enhancement & Denoising")
    print("="*60)
    
    # Read the image
    print(f"\nReading image: {filepath}")
    img = cv2.imread(filepath)
    if img is None:
        print(f"[ERROR] Error: Could not read image '{filepath}'")
        print("Please ensure the oculus.jpg file is in the same directory.")
        return
    
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    print(f"[OK] Image loaded successfully")
    print(f"   Size: {img.shape[1]}x{img.shape[0]} pixels")
    print(f"   Channels: {img.shape[2]}")
    
    print(f"\nApplying enhancement and denoising algorithms...")
    
    # 1. Histogram Equalization
    print("  1. Histogram Equalization...")
    img_yuv = cv2.cvtColor(img, cv2.COLOR_BGR2YUV)
    img_yuv[:,:,0] = cv2.equalizeHist(img_yuv[:,:,0])
    hist_eq = cv2.cvtColor(img_yuv, cv2.COLOR_YUV2RGB)
    
    # 2. CLAHE (Contrast Limited Adaptive Histogram Equalization)
    print("  2. CLAHE (Contrast Limited Adaptive Histogram Equalization)...")
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    img_lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    img_lab[:,:,0] = clahe.apply(img_lab[:,:,0])
    clahe_img = cv2.cvtColor(img_lab, cv2.COLOR_LAB2RGB)
    
    # 3. Gaussian Blur (Denoising)
    print("  3. Gaussian Blur...")
    gaussian = cv2.GaussianBlur(img_rgb, (5,5), 0)
    
    # 4. Bilateral Filter (Edge-preserving denoising)
    print("  4. Bilateral Filter...")
    bilateral = cv2.bilateralFilter(img_rgb, 9, 75, 75)
    
    # 5. Median Blur (Salt-and-pepper noise removal)
    print("  5. Median Blur...")
    median = cv2.medianBlur(img_rgb, 5)
    
    # 6. Non-Local Means Denoising
    print("  6. Non-Local Means Denoising...")
    nlm_denoised = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)
    nlm_denoised = cv2.cvtColor(nlm_denoised, cv2.COLOR_BGR2RGB)
    
    # 7. Retinex-Based Enhancement (MSR - Multi-Scale Retinex)
    print("  7. Retinex-Based Enhancement (MSR)...")
    img_float = img.astype(np.float64)
    retinex = multi_scale_retinex(img_float, sigma_list=[15, 80, 250])
    # Normalize and convert back to uint8
    retinex_normalized = np.zeros_like(retinex)
    for i in range(3):
        retinex_normalized[:, :, i] = cv2.normalize(retinex[:, :, i], None, 0, 255, cv2.NORM_MINMAX)
    retinex_img = retinex_normalized.astype(np.uint8)
    retinex_img = cv2.cvtColor(retinex_img, cv2.COLOR_BGR2RGB)
    
    print("[OK] All algorithms applied successfully!")
    
    # Save individual enhanced images
    print(f"\nSaving enhanced images...")
    cv2.imwrite('enhanced_hist_eq.jpg', cv2.cvtColor(hist_eq, cv2.COLOR_RGB2BGR))
    cv2.imwrite('enhanced_clahe.jpg', cv2.cvtColor(clahe_img, cv2.COLOR_RGB2BGR))
    cv2.imwrite('denoise_gaussian.jpg', cv2.cvtColor(gaussian, cv2.COLOR_RGB2BGR))
    cv2.imwrite('denoise_bilateral.jpg', cv2.cvtColor(bilateral, cv2.COLOR_RGB2BGR))
    cv2.imwrite('denoise_median.jpg', cv2.cvtColor(median, cv2.COLOR_RGB2BGR))
    cv2.imwrite('denoise_nlm.jpg', cv2.cvtColor(nlm_denoised, cv2.COLOR_RGB2BGR))
    cv2.imwrite('enhanced_retinex_msr.jpg', cv2.cvtColor(retinex_img, cv2.COLOR_RGB2BGR))
    
    print("  [OK] enhanced_hist_eq.jpg")
    print("  [OK] enhanced_clahe.jpg")
    print("  [OK] denoise_gaussian.jpg")
    print("  [OK] denoise_bilateral.jpg")
    print("  [OK] denoise_median.jpg")
    print("  [OK] denoise_nlm.jpg")
    print("  [OK] enhanced_retinex_msr.jpg")
    
    # Create comprehensive comparison visualization
    print(f"\nCreating comparison visualization...")
    
    images = [img_rgb, hist_eq, clahe_img, gaussian, bilateral, median, nlm_denoised, retinex_img]
    titles = ['Original', 'Histogram Eq', 'CLAHE', 'Gaussian Blur', 
              'Bilateral Filter', 'Median Blur', 'NLM Denoising', 'Retinex (MSR)']
    
    # Create a large comparison plot
    fig, axes = plt.subplots(2, 4, figsize=(20, 10))
    axes = axes.flatten()
    
    for i in range(8):
        axes[i].imshow(images[i])
        axes[i].set_title(titles[i], fontsize=12, fontweight='bold')
        axes[i].axis('off')
    
    plt.tight_layout()
    plt.savefig('image_enhancement_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"[OK] Comparison saved as: image_enhancement_comparison.png")
    
    # Create before/after comparison with histograms
    print(f"\nCreating before/after comparison...")
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    
    axes[0].imshow(img_rgb)
    axes[0].set_title('Original Image', fontsize=14, fontweight='bold')
    axes[0].axis('off')
    
    axes[1].imshow(clahe_img)
    axes[1].set_title('Enhanced (CLAHE)', fontsize=14, fontweight='bold')
    axes[1].axis('off')
    
    axes[2].imshow(retinex_img)
    axes[2].set_title('Enhanced (Retinex MSR)', fontsize=14, fontweight='bold')
    axes[2].axis('off')
    
    plt.tight_layout()
    plt.savefig('before_after_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"[OK] Before/After comparison saved as: before_after_comparison.png")
    
    # Algorithm comparison report
    print(f"\nAlgorithm Comparison Report:")
    print("-" * 60)
    print("1. Histogram Equalization:")
    print("   - Improves global contrast")
    print("   - May over-enhance some regions")
    print()
    print("2. CLAHE:")
    print("   - Adaptive contrast enhancement")
    print("   - Best for underwater/low-contrast images")
    print("   - Prevents over-amplification")
    print()
    print("3. Gaussian Blur:")
    print("   - Simple smoothing")
    print("   - Reduces high-frequency noise")
    print("   - Blurs edges")
    print()
    print("4. Bilateral Filter:")
    print("   - Edge-preserving smoothing")
    print("   - Maintains sharp boundaries")
    print("   - Slower than Gaussian")
    print()
    print("5. Median Blur:")
    print("   - Excellent for salt-and-pepper noise")
    print("   - Preserves edges better than Gaussian")
    print()
    print("6. Non-Local Means:")
    print("   - Advanced denoising")
    print("   - Best quality but slowest")
    print("   - Preserves texture and details")
    print()
    print("7. Retinex (MSR) ⭐ NEW:")
    print("   - Mimics human visual perception")
    print("   - Excellent for underwater/low-light images")
    print("   - Removes haze and improves natural color tones")
    print("   - Dynamic range compression")
    print("   - Best for challenging lighting conditions")
    print("-" * 60)
    
    print("\n" + "="*60)
    print("[OK] Problem 2 Completed Successfully!")
    print("="*60)
    
    return images


if __name__ == "__main__":
    # Check if image file exists
    if not os.path.exists('oculus.jpg'):
        print("[ERROR] Error: 'oculus.jpg' file not found!")
        print("Please ensure the oculus.jpg file is in the same directory.")
        print("\nTip: Creating a sample image for testing...")
        
        # Create a sample image
        img = np.ones((400, 600, 3), dtype=np.uint8) * 120
        cv2.circle(img, (200, 200), 80, (200, 50, 50), -1)
        cv2.circle(img, (400, 200), 80, (50, 50, 200), -1)
        noise = np.random.randint(-30, 30, img.shape, dtype=np.int16)
        img = np.clip(img.astype(np.int16) + noise, 0, 255).astype(np.uint8)
        cv2.putText(img, 'OCULUS TEST IMAGE', (150, 350), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.imwrite('oculus.jpg', img)
        print("[OK] Sample oculus.jpg created! Running enhancement...\n")
    
    enhance_and_denoise_image()
