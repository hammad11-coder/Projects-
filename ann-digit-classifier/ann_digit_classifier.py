"""
Handwritten Digit Recognition using an Artificial Neural Network (PyTorch)
----------------------------------------------------------------------------
Builds a feedforward ANN from scratch (manual backpropagation via autograd),
trains it on the scikit-learn Digits dataset (8x8 grayscale handwritten
digit images, 10 classes), and runs a hyperparameter tuning study over
learning rate and hidden layer size.

Author: Hammad Sheikh
"""

import numpy as np
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix, accuracy_score

RANDOM_STATE = 42
torch.manual_seed(RANDOM_STATE)
np.random.seed(RANDOM_STATE)


class ANN(nn.Module):
    """Simple feedforward ANN: input -> hidden -> hidden -> output."""

    def __init__(self, input_size=64, hidden_size=64, num_classes=10):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size // 2),
            nn.ReLU(),
            nn.Linear(hidden_size // 2, num_classes),
        )

    def forward(self, x):
        return self.net(x)


def load_data():
    digits = load_digits()
    X, y = digits.data, digits.target

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y
    )

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    X_train_t = torch.tensor(X_train, dtype=torch.float32)
    y_train_t = torch.tensor(y_train, dtype=torch.long)
    X_test_t = torch.tensor(X_test, dtype=torch.float32)
    y_test_t = torch.tensor(y_test, dtype=torch.long)

    return X_train_t, y_train_t, X_test_t, y_test_t, digits


def train_model(model, X_train, y_train, X_test, y_test, lr=0.01, epochs=150):
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=lr)

    train_losses, test_accuracies = [], []

    for epoch in range(epochs):
        model.train()
        optimizer.zero_grad()
        outputs = model(X_train)
        loss = criterion(outputs, y_train)
        loss.backward()          # backpropagation
        optimizer.step()         # gradient descent step

        model.eval()
        with torch.no_grad():
            test_outputs = model(X_test)
            test_preds = torch.argmax(test_outputs, dim=1)
            acc = (test_preds == y_test).float().mean().item()

        train_losses.append(loss.item())
        test_accuracies.append(acc)

    return train_losses, test_accuracies


def hyperparameter_search(X_train, y_train, X_test, y_test):
    configs = [
        {"lr": 0.001, "hidden_size": 32},
        {"lr": 0.01, "hidden_size": 32},
        {"lr": 0.01, "hidden_size": 64},
        {"lr": 0.05, "hidden_size": 64},
        {"lr": 0.01, "hidden_size": 128},
    ]

    results = []
    for cfg in configs:
        model = ANN(hidden_size=cfg["hidden_size"])
        _, accs = train_model(
            model, X_train, y_train, X_test, y_test, lr=cfg["lr"], epochs=100
        )
        final_acc = accs[-1]
        results.append({**cfg, "final_test_acc": round(final_acc, 4)})

    return sorted(results, key=lambda r: -r["final_test_acc"])


def plot_training_curves(train_losses, test_accuracies, out_dir="images"):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    axes[0].plot(train_losses, color="#4C72B0")
    axes[0].set_title("Training Loss over Epochs")
    axes[0].set_xlabel("Epoch")
    axes[0].set_ylabel("Cross-Entropy Loss")

    axes[1].plot(test_accuracies, color="#55A868")
    axes[1].set_title("Test Accuracy over Epochs")
    axes[1].set_xlabel("Epoch")
    axes[1].set_ylabel("Accuracy")
    axes[1].set_ylim(0, 1)

    fig.tight_layout()
    fig.savefig(f"{out_dir}/training_curves.png", dpi=150)
    plt.close(fig)


def plot_hyperparam_comparison(results, out_dir="images"):
    labels = [f"lr={r['lr']}\nh={r['hidden_size']}" for r in results]
    accs = [r["final_test_acc"] for r in results]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(labels, accs, color="#C44E52")
    ax.set_ylabel("Final Test Accuracy")
    ax.set_title("Hyperparameter Tuning: Learning Rate & Hidden Size")
    ax.set_ylim(0, 1)
    for bar, acc in zip(bars, accs):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            acc + 0.02,
            str(acc),
            ha="center",
            fontweight="bold",
        )
    fig.tight_layout()
    fig.savefig(f"{out_dir}/hyperparameter_comparison.png", dpi=150)
    plt.close(fig)


def plot_confusion_matrix(model, X_test, y_test, out_dir="images"):
    model.eval()
    with torch.no_grad():
        preds = torch.argmax(model(X_test), dim=1).numpy()

    cm = confusion_matrix(y_test.numpy(), preds)
    fig, ax = plt.subplots(figsize=(7, 6))
    im = ax.imshow(cm, cmap="Blues")
    ax.set_xticks(range(10))
    ax.set_yticks(range(10))
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    ax.set_title("Confusion Matrix")
    for i in range(10):
        for j in range(10):
            ax.text(j, i, cm[i, j], ha="center", va="center",
                     color="white" if cm[i, j] > cm.max() / 2 else "black")
    fig.colorbar(im, ax=ax)
    fig.tight_layout()
    fig.savefig(f"{out_dir}/confusion_matrix.png", dpi=150)
    plt.close(fig)

    acc = accuracy_score(y_test.numpy(), preds)
    return acc


def plot_sample_predictions(model, X_test, y_test, digits, out_dir="images"):
    model.eval()
    with torch.no_grad():
        preds = torch.argmax(model(X_test[:10]), dim=1).numpy()

    fig, axes = plt.subplots(2, 5, figsize=(10, 4.5))
    for i, ax in enumerate(axes.flat):
        img = X_test[i].numpy().reshape(8, 8)
        ax.imshow(img, cmap="gray")
        true_label = y_test[i].item()
        pred_label = preds[i]
        color = "green" if true_label == pred_label else "red"
        ax.set_title(f"True: {true_label} Pred: {pred_label}", color=color, fontsize=10)
        ax.axis("off")
    fig.suptitle("Sample Predictions")
    fig.tight_layout()
    fig.savefig(f"{out_dir}/sample_predictions.png", dpi=150)
    plt.close(fig)


def main():
    X_train, y_train, X_test, y_test, digits = load_data()

    print("=== Hyperparameter Tuning ===")
    hp_results = hyperparameter_search(X_train, y_train, X_test, y_test)
    for r in hp_results:
        print(r)
    plot_hyperparam_comparison(hp_results)

    best_cfg = hp_results[0]
    print(f"\nBest config: {best_cfg}")

    print("\n=== Training Final Model ===")
    final_model = ANN(hidden_size=best_cfg["hidden_size"])
    train_losses, test_accuracies = train_model(
        final_model, X_train, y_train, X_test, y_test,
        lr=best_cfg["lr"], epochs=200
    )
    plot_training_curves(train_losses, test_accuracies)

    final_acc = plot_confusion_matrix(final_model, X_test, y_test)
    plot_sample_predictions(final_model, X_test, y_test, digits)

    print(f"\nFinal test accuracy: {final_acc:.4f}")


if __name__ == "__main__":
    main()
