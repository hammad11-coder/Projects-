# Handwritten Digit Recognition — Artificial Neural Network (PyTorch)

A feedforward Artificial Neural Network built from scratch in PyTorch to classify handwritten digits (0-9), with manual backpropagation, an Adam optimizer, and a hyperparameter tuning study across learning rate and hidden layer size.

## Problem Statement

Classify 8x8 grayscale images of handwritten digits (the scikit-learn Digits dataset, 1,797 samples) into one of 10 classes (0-9).

## Architecture

```
Input (64) -> Linear -> ReLU -> Linear -> ReLU -> Linear -> Output (10)
```

- Loss: Cross-Entropy
- Optimizer: Adam
- Backpropagation: `loss.backward()` + `optimizer.step()` (PyTorch autograd)

## Hyperparameter Tuning

Five configurations were tested, varying learning rate (0.001-0.05) and hidden layer size (32-128):

| Learning Rate | Hidden Size | Final Test Accuracy |
|---|---|---|
| 0.01 | 32 | **0.975** |
| 0.01 | 64 | 0.972 |
| 0.01 | 128 | 0.967 |
| 0.05 | 64 | 0.964 |
| 0.001 | 32 | 0.861 |

![Hyperparameter Comparison](images/hyperparameter_comparison.png)

Best configuration: **lr=0.01, hidden_size=32** — a smaller network with a moderate learning rate generalized best on this relatively simple, low-resolution dataset, while a very low learning rate (0.001) clearly underfit within the training budget.

## Training Results (Final Model)

![Training Curves](images/training_curves.png)

Final test accuracy: **96.7%**

### Confusion Matrix
![Confusion Matrix](images/confusion_matrix.png)

### Sample Predictions
![Sample Predictions](images/sample_predictions.png)

## Tech Stack

Python, PyTorch, scikit-learn, Matplotlib, NumPy

## How to Run

```bash
pip install -r requirements.txt
python ann_digit_classifier.py
```

Outputs: four plots saved to `images/`, printed accuracy and tuning results to console.

## Key Takeaways

- Backpropagation via PyTorch autograd correctly minimizes cross-entropy loss, with training loss and test accuracy converging within ~100 epochs.
- Hyperparameter tuning matters even on "simple" datasets — the wrong learning rate (too low) leaves 11+ points of accuracy on the table.
- Most confusion occurs between visually similar digit pairs, visible in the confusion matrix (e.g. 8s and 9s).
