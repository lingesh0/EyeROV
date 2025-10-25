"""
Problem 3: Simple Neural Network Classifier (Lightweight Version)
Task: Create a neural network that can predict positive and negative integers
Using: scikit-learn MLPClassifier (no TensorFlow required)
"""

import numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
import pickle
import os

def build_and_train_nn():
    """
    Build and train a simple neural network to classify positive vs negative integers.
    """
    print("="*60)
    print("PROBLEM 3: Neural Network Integer Classifier")
    print("   (Lightweight scikit-learn version)")
    print("="*60)
    
    print("\nGenerating training dataset...")
    # Generate training data: integers from -100 to 100
    X = np.arange(-100, 101).reshape(-1, 1).astype(np.float32)
    y = np.array([1 if i > 0 else 0 for i in X]).astype(np.int32)
    
    print(f"  Dataset size: {len(X)} samples")
    print(f"  Input range: {int(X.min())} to {int(X.max())}")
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
    print("   Architecture: Input(1) -> Hidden(16,ReLU) -> Hidden(8,ReLU) -> Output(1,Sigmoid)")
    
    model = MLPClassifier(
        hidden_layer_sizes=(16, 8, 4),
        activation='relu',
        solver='adam',
        max_iter=500,
        random_state=42,
        verbose=False
    )
    
    # Train the model
    print(f"\nTraining the model...")
    model.fit(X_train, y_train)
    
    print("[OK] Training completed!")
    
    # Evaluate the model
    print(f"\nModel Evaluation:")
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    train_acc = accuracy_score(y_train, y_pred_train)
    test_acc = accuracy_score(y_test, y_pred_test)
    
    print(f"  Training Accuracy: {train_acc*100:.2f}%")
    print(f"  Test Accuracy: {test_acc*100:.2f}%")
    print(f"  Iterations: {model.n_iter_}")
    
    # Test predictions on various inputs
    print(f"\nSample Predictions:")
    print("-" * 60)
    test_values = [50, 10, 5, 1, 0, -1, -5, -10, -50, 100, -100]
    
    print(f"{'Input':<10} {'Prediction':<15} {'Probability':<20} {'Class'}")
    print("-" * 60)
    
    for val in test_values:
        pred_class = model.predict([[val]])[0]
        pred_proba = model.predict_proba([[val]])[0]
        confidence = pred_proba[pred_class]
        class_name = "Positive" if pred_class == 1 else "Negative/Zero"
        print(f"{val:<10} {pred_class:<15} {confidence*100:>5.2f}%             {class_name}")
    
    print("-" * 60)
    
    # Save the model
    print(f"\nSaving model...")
    with open('integer_sign_classifier.pkl', 'wb') as f:
        pickle.dump(model, f)
    print(f"[OK] Model saved as: integer_sign_classifier.pkl")
    
    # Create visualizations
    print(f"\nCreating visualizations...")
    
    # Plot 1: Loss curve
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(model.loss_curve_, linewidth=2, color='blue')
    ax.set_xlabel('Iteration', fontsize=12)
    ax.set_ylabel('Loss', fontsize=12)
    ax.set_title('Model Training Loss Over Time', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('training_history.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"[OK] Training history saved as: training_history.png")
    
    # Plot 2: Decision boundary
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Generate predictions for a range of values
    x_range = np.linspace(-110, 110, 500).reshape(-1, 1)
    predictions_proba = model.predict_proba(x_range)[:, 1]
    predictions = model.predict(x_range)
    
    # Plot the decision boundary
    ax.plot(x_range, predictions_proba, 'b-', linewidth=3, label='Model Prediction Probability')
    ax.axhline(y=0.5, color='r', linestyle='--', linewidth=2, label='Decision Boundary (0.5)')
    ax.axvline(x=0, color='g', linestyle='--', linewidth=2, alpha=0.5, label='True Boundary (0)')
    
    # Shade regions
    ax.fill_between(x_range.flatten(), 0, predictions_proba, 
                     where=(predictions_proba >= 0.5), alpha=0.3, color='green', label='Predicted Positive')
    ax.fill_between(x_range.flatten(), 0, predictions_proba, 
                     where=(predictions_proba < 0.5), alpha=0.3, color='red', label='Predicted Negative')
    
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
    cm = confusion_matrix(y_test, y_pred_test)
    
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
    print(classification_report(y_test, y_pred_test, 
                               target_names=['Negative/Zero', 'Positive']))
    print("-" * 60)
    
    # Model architecture summary
    print(f"\nModel Architecture Details:")
    print(f"  Input layer: 1 neuron")
    for i, layer_size in enumerate(model.hidden_layer_sizes, 1):
        print(f"  Hidden layer {i}: {layer_size} neurons (ReLU activation)")
    print(f"  Output layer: 1 neuron (Sigmoid activation)")
    print(f"  Total parameters: ~{sum([model.coefs_[i].size + model.intercepts_[i].size for i in range(len(model.coefs_))])}")
    
    print("\n" + "="*60)
    print("[OK] Problem 3 Completed Successfully!")
    print("="*60)
    
    print("\nGenerated Files:")
    print("  - integer_sign_classifier.pkl (scikit-learn model)")
    print("  - training_history.png")
    print("  - decision_boundary.png")
    print("  - confusion_matrix.png")
    
    print("\nNote: This solution uses scikit-learn's MLPClassifier")
    print("   instead of TensorFlow due to disk space constraints.")
    print("   Both are valid neural network implementations!")
    
    return model


if __name__ == "__main__":
    build_and_train_nn()
