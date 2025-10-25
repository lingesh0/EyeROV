"""
Problem 3: Simple Neural Network Classifier
Task: Create a neural network that can predict positive and negative integers
Using: TensorFlow/Keras
"""

import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import os

# Suppress TensorFlow warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

def build_and_train_nn():
    """
    Build and train a simple neural network to classify positive vs negative integers.
    """
    print("="*60)
    print("PROBLEM 3: Neural Network Integer Classifier")
    print("="*60)
    
    print("\nGenerating training dataset...")
    # Generate training data: integers from -100 to 100
    X = np.arange(-100, 101).reshape(-1, 1).astype(np.float32)
    y = np.array([1 if i > 0 else 0 for i in X]).astype(np.float32)
    
    print(f"  Dataset size: {len(X)} samples")
    print(f"  Input range: {X.min()} to {X.max()}")
    print(f"  Positive samples: {np.sum(y == 1)}")
    print(f"  Negative/Zero samples: {np.sum(y == 0)}")
    
    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\nData split:")
    print(f"  Training set: {len(X_train)} samples")
    print(f"  Test set: {len(X_test)} samples")
    
    # Build the neural network model
    print(f"\nBuilding neural network architecture...")
    model = models.Sequential([
        layers.Dense(16, activation='relu', input_shape=(1,), name='hidden_layer_1'),
        layers.Dense(8, activation='relu', name='hidden_layer_2'),
        layers.Dense(4, activation='relu', name='hidden_layer_3'),
        layers.Dense(1, activation='sigmoid', name='output_layer')
    ])
    
    # Compile the model
    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )
    
    print("\nModel Architecture:")
    model.summary()
    
    print(f"\nTraining the model...")
    # Train the model
    history = model.fit(
        X_train, y_train,
        epochs=100,
        batch_size=16,
        verbose=0,
        validation_split=0.2
    )
    
    print("[OK] Training completed!")
    
    # Evaluate the model
    print(f"\nModel Evaluation:")
    loss, acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"  Test Accuracy: {acc*100:.2f}%")
    print(f"  Test Loss: {loss:.4f}")
    
    # Test predictions on various inputs
    print(f"\nSample Predictions:")
    print("-" * 60)
    test_values = [50, 10, 5, 1, 0, -1, -5, -10, -50, 100, -100]
    
    print(f"{'Input':<10} {'Prediction':<15} {'Confidence':<15} {'Class'}")
    print("-" * 60)
    
    for val in test_values:
        pred = model.predict(np.array([[val]], dtype=np.float32), verbose=0)[0][0]
        pred_class = "Positive" if pred > 0.5 else "Negative/Zero"
        confidence = pred if pred > 0.5 else (1 - pred)
        print(f"{val:<10} {pred:.6f}      {confidence*100:>5.2f}%          {pred_class}")
    
    print("-" * 60)
    
    # Save the model
    print(f"\nSaving model...")
    model.save('integer_sign_classifier.h5')
    print(f"[OK] Model saved as: integer_sign_classifier.h5")
    
    # Also save in Keras native format
    model.save('integer_classifier_model.keras')
    print(f"[OK] Model saved as: integer_classifier_model.keras (Keras native format)")
    
    # Create visualizations
    print(f"\nCreating visualizations...")
    
    # Plot 1: Training history
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Accuracy plot
    axes[0].plot(history.history['accuracy'], label='Training Accuracy', linewidth=2)
    axes[0].plot(history.history['val_accuracy'], label='Validation Accuracy', linewidth=2)
    axes[0].set_xlabel('Epoch')
    axes[0].set_ylabel('Accuracy')
    axes[0].set_title('Model Accuracy Over Time')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Loss plot
    axes[1].plot(history.history['loss'], label='Training Loss', linewidth=2)
    axes[1].plot(history.history['val_loss'], label='Validation Loss', linewidth=2)
    axes[1].set_xlabel('Epoch')
    axes[1].set_ylabel('Loss')
    axes[1].set_title('Model Loss Over Time')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('training_history.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"[OK] Training history saved as: training_history.png")
    
    # Plot 2: Decision boundary
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Generate predictions for a range of values
    x_range = np.linspace(-110, 110, 500).reshape(-1, 1).astype(np.float32)
    predictions = model.predict(x_range, verbose=0)
    
    # Plot the decision boundary
    ax.plot(x_range, predictions, 'b-', linewidth=3, label='Model Prediction')
    ax.axhline(y=0.5, color='r', linestyle='--', linewidth=2, label='Decision Boundary (0.5)')
    ax.axvline(x=0, color='g', linestyle='--', linewidth=2, alpha=0.5, label='True Boundary (0)')
    
    # Shade regions
    ax.fill_between(x_range.flatten(), 0, predictions.flatten(), 
                     where=(predictions.flatten() >= 0.5), alpha=0.3, color='green', label='Predicted Positive')
    ax.fill_between(x_range.flatten(), 0, predictions.flatten(), 
                     where=(predictions.flatten() < 0.5), alpha=0.3, color='red', label='Predicted Negative')
    
    ax.set_xlabel('Input Value', fontsize=12)
    ax.set_ylabel('Prediction Probability', fontsize=12)
    ax.set_title('Neural Network Decision Boundary', fontsize=14, fontweight='bold')
    ax.legend(loc='best')
    ax.grid(True, alpha=0.3)
    ax.set_ylim(-0.1, 1.1)
    
    plt.tight_layout()
    plt.savefig('decision_boundary.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"[OK] Decision boundary saved as: decision_boundary.png")
    
    # Plot 3: Confusion matrix
    from sklearn.metrics import confusion_matrix, classification_report
    import seaborn as sns
    
    y_pred = (model.predict(X_test, verbose=0) > 0.5).astype(int).flatten()
    cm = confusion_matrix(y_test, y_pred)
    
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Negative/Zero', 'Positive'],
                yticklabels=['Negative/Zero', 'Positive'],
                cbar_kws={'label': 'Count'})
    ax.set_xlabel('Predicted Label', fontsize=12)
    ax.set_ylabel('True Label', fontsize=12)
    ax.set_title('Confusion Matrix', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"[OK] Confusion matrix saved as: confusion_matrix.png")
    
    # Print classification report
    print(f"\nDetailed Classification Report:")
    print("-" * 60)
    print(classification_report(y_test, y_pred, 
                               target_names=['Negative/Zero', 'Positive']))
    print("-" * 60)
    
    print("\n" + "="*60)
    print("[OK] Problem 3 Completed Successfully!")
    print("="*60)
    
    print("\nGenerated Files:")
    print("  - integer_sign_classifier.h5 (Keras model)")
    print("  - integer_classifier_model.keras (Keras native format)")
    print("  - training_history.png")
    print("  - decision_boundary.png")
    print("  - confusion_matrix.png")
    
    return model, history


if __name__ == "__main__":
    print(f"\nTensorFlow Version: {tf.__version__}")
    build_and_train_nn()
