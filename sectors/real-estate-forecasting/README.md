# Real-Estate House-Price Prediction

A regression pipeline that predicts residential house sale prices from property
features, using a **stacked ensemble** of gradient-boosting and linear models.
Part of a multi-sector deep-learning / machine-learning portfolio (real-estate
sector).

---

## Approach

1. **Preprocessing** — load `train.csv` / `test.csv`, encode categoricals
   (ordinal), impute missing values, and log-transform the skewed target
   (`SalePrice` → `log1p`).
2. **Feature analysis** — correlation heatmaps to surface the strongest price
   drivers.
3. **Ensemble model** — K-Fold cross-validated blend of **LightGBM**, **XGBoost**,
   **CatBoost**, and **Ridge** regression for robust real-world predictions.
4. **Evaluation** — predictions inverse-transformed back to price scale, with
   per-row absolute and percentage error analysis.

---

## Repository layout

```
House_price_prediction.ipynb      # full notebook: preprocessing → ensemble → evaluation
train.csv / test.csv              # raw data
X_train_cleaned.csv / X_test_cleaned.csv / y_train.csv   # processed features/target
model_predictions_evaluation.csv  # per-row error analysis
submission_updated.csv            # final predictions
```

---

## Getting started

```bash
pip install pandas numpy scikit-learn lightgbm xgboost catboost matplotlib seaborn jupyter
jupyter notebook House_price_prediction.ipynb
```

Run the cells top to bottom to reproduce preprocessing, training, and evaluation.

---

## Tech stack

**Python** · **scikit-learn** · **LightGBM** · **XGBoost** · **CatBoost** ·
**pandas / NumPy** · **matplotlib / seaborn**
