# Diabetes Disease Progression Prediction

A regression-based machine learning project that predicts quantitative diabetes disease progression one year after baseline, using patient physiological measurements. Four regression models are trained and compared with proper preprocessing, cross-validation, and evaluation.

## Problem Statement

Given 10 baseline features per patient — age, sex, BMI, average blood pressure, and 6 blood serum measurements — predict a continuous score representing disease progression after one year. This is the classic Diabetes dataset used widely for regression benchmarking.

## Approach

1. **EDA** — feature correlation analysis to understand relationships between physiological measurements and disease progression.
2. **Preprocessing** — train/test split (80/20) and feature standardization (`StandardScaler`).
3. **Modeling** — four models trained and compared:
   - Linear Regression (baseline)
   - Ridge Regression (L2 regularization)
   - Lasso Regression (L1 regularization, feature selection)
   - Random Forest Regressor (non-linear ensemble)
4. **Evaluation** — MAE, RMSE, R² on held-out test set, plus 5-fold cross-validation R² to check for overfitting.
5. **Interpretability** — feature importance ranking from the Random Forest model to identify which physiological factors drive predictions.

## Results

| Model | MAE | RMSE | R² (test) | R² (5-fold CV mean) |
|---|---|---|---|---|
| Random Forest | 43.07 | 52.98 | 0.470 | 0.411 |
| Lasso Regression | 42.81 | 53.71 | 0.456 | 0.451 |
| Ridge Regression | 42.81 | 53.78 | 0.454 | 0.451 |
| Linear Regression | 42.79 | 53.85 | 0.453 | 0.449 |

*Note: performance is intentionally modest — this reflects the real, noisy relationship between physiological measurements and disease progression in the actual clinical dataset, rather than an inflated result from an easy or synthetic problem.*

### Model Comparison
![Model Comparison](images/model_comparison.png)

### Actual vs Predicted (Best Model)
![Actual vs Predicted](images/actual_vs_predicted.png)

### Feature Importance
![Feature Importance](images/feature_importance.png)

### Correlation Heatmap
![Correlation Heatmap](images/correlation_heatmap.png)

## Tech Stack

Python, scikit-learn, pandas, NumPy, Matplotlib

## How to Run

```bash
pip install -r requirements.txt
python regression_analysis.py
```

Outputs: `results.csv` and four plots saved in `images/`.

## Key Takeaways

- BMI and blood serum measurement (s5) are the strongest predictors of disease progression.
- Regularized linear models (Ridge/Lasso) perform comparably to a tuned Random Forest here, suggesting the underlying relationship is largely linear.
- Cross-validation scores are close to test scores across models, indicating no significant overfitting.
