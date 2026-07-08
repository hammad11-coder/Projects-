"""
Diabetes Disease Progression Prediction
-----------------------------------------
Compares multiple regression models (Linear, Ridge, Lasso, Random Forest)
to predict quantitative disease progression one year after baseline,
using the classic Diabetes dataset (442 patients, 10 baseline features:
age, sex, BMI, blood pressure, and 6 blood serum measurements).

Author: Hammad Sheikh
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

RANDOM_STATE = 42


def load_data():
    data = load_diabetes(as_frame=True)
    X = data.data
    y = data.target
    return X, y


def eda(X, y, out_dir="images"):
    # Correlation heatmap
    df = X.copy()
    df["target"] = y
    corr = df.corr()

    fig, ax = plt.subplots(figsize=(8, 6))
    im = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr.columns)))
    ax.set_yticks(range(len(corr.columns)))
    ax.set_xticklabels(corr.columns, rotation=45, ha="right")
    ax.set_yticklabels(corr.columns)
    fig.colorbar(im, ax=ax, label="Correlation")
    ax.set_title("Feature Correlation Heatmap")
    fig.tight_layout()
    fig.savefig(f"{out_dir}/correlation_heatmap.png", dpi=150)
    plt.close(fig)


def train_and_evaluate(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    models = {
        "Linear Regression": LinearRegression(),
        "Ridge Regression": Ridge(alpha=1.0),
        "Lasso Regression": Lasso(alpha=0.1),
        "Random Forest": RandomForestRegressor(
            n_estimators=200, max_depth=4, random_state=RANDOM_STATE
        ),
    }

    results = []
    predictions = {}

    for name, model in models.items():
        model.fit(X_train_scaled, y_train)
        preds = model.predict(X_test_scaled)
        predictions[name] = preds

        mae = mean_absolute_error(y_test, preds)
        rmse = np.sqrt(mean_squared_error(y_test, preds))
        r2 = r2_score(y_test, preds)
        cv_scores = cross_val_score(
            model, X_train_scaled, y_train, cv=5, scoring="r2"
        )

        results.append(
            {
                "Model": name,
                "MAE": round(mae, 2),
                "RMSE": round(rmse, 2),
                "R2 (test)": round(r2, 3),
                "R2 (5-fold CV mean)": round(cv_scores.mean(), 3),
            }
        )

    results_df = pd.DataFrame(results).sort_values("R2 (test)", ascending=False)
    return results_df, predictions, y_test, models


def plot_model_comparison(results_df, out_dir="images"):
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(results_df["Model"], results_df["R2 (test)"], color="#4C72B0")
    ax.set_ylabel("R² Score (test set)")
    ax.set_title("Model Comparison - R² Score")
    ax.set_ylim(0, 1)
    for i, v in enumerate(results_df["R2 (test)"]):
        ax.text(i, v + 0.02, str(v), ha="center", fontweight="bold")
    plt.xticks(rotation=15)
    fig.tight_layout()
    fig.savefig(f"{out_dir}/model_comparison.png", dpi=150)
    plt.close(fig)


def plot_actual_vs_predicted(y_test, predictions, best_model_name, out_dir="images"):
    preds = predictions[best_model_name]
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.scatter(y_test, preds, alpha=0.6, color="#55A868", edgecolor="k")
    lims = [min(y_test.min(), preds.min()), max(y_test.max(), preds.max())]
    ax.plot(lims, lims, "r--", label="Perfect Prediction")
    ax.set_xlabel("Actual Progression Score")
    ax.set_ylabel("Predicted Progression Score")
    ax.set_title(f"Actual vs Predicted ({best_model_name})")
    ax.legend()
    fig.tight_layout()
    fig.savefig(f"{out_dir}/actual_vs_predicted.png", dpi=150)
    plt.close(fig)


def plot_feature_importance(model, feature_names, out_dir="images"):
    importances = model.feature_importances_
    idx = np.argsort(importances)[::-1]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(np.array(feature_names)[idx], importances[idx], color="#C44E52")
    ax.set_ylabel("Importance")
    ax.set_title("Feature Importance (Random Forest)")
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(f"{out_dir}/feature_importance.png", dpi=150)
    plt.close(fig)


def main():
    X, y = load_data()
    eda(X, y)

    results_df, predictions, y_test, models = train_and_evaluate(X, y)

    print("\n=== Model Comparison ===")
    print(results_df.to_string(index=False))
    results_df.to_csv("results.csv", index=False)

    plot_model_comparison(results_df)

    best_model_name = results_df.iloc[0]["Model"]
    plot_actual_vs_predicted(y_test, predictions, best_model_name)

    plot_feature_importance(models["Random Forest"], X.columns)

    print(f"\nBest model: {best_model_name}")
    print("Plots saved to images/, results saved to results.csv")


if __name__ == "__main__":
    main()
