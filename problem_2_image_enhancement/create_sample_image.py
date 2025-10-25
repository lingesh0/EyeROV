"""
Create a sample oculus.jpg image for testing Problem 2
"""
import cv2
import numpy as np

print("Creating sample oculus.jpg image...")

# Create a sample image with some patterns
img = np.ones((400, 600, 3), dtype=np.uint8) * 120

# Add some circles (like Oculus logo)
cv2.circle(img, (200, 200), 80, (200, 50, 50), -1)
cv2.circle(img, (400, 200), 80, (50, 50, 200), -1)

# Add some noise for testing denoising
noise = np.random.randint(-30, 30, img.shape, dtype=np.int16)
img = np.clip(img.astype(np.int16) + noise, 0, 255).astype(np.uint8)

# Add some text
cv2.putText(img, 'OCULUS TEST IMAGE', (150, 350), 
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

# Save the image
cv2.imwrite('oculus.jpg', img)
print("[OK] Sample oculus.jpg created successfully!")
