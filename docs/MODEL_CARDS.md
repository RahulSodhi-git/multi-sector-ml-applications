# Model cards

## Healthcare drug classification

- **Intended use:** educational demonstration of supervised multi-class classification.
- **Data:** 200 patient records with age, sex, blood pressure, cholesterol, sodium-to-potassium ratio, and a drug label.
- **Method:** engineered interaction features, categorical encoding, SMOTE, and XGBoost.
- **Key limitations:** very small dataset; synthetic oversampling; no external validation, probability calibration, subgroup analysis, or clinical governance.
- **Do not use for:** prescriptions, diagnosis, triage, or patient-specific medical decisions.

## Battery anomaly detection

- **Intended use:** research workflow for identifying unusual battery sensor observations and visualizing degradation trends.
- **Data:** external spreadsheet containing voltage, current, resistance, temperature, capacity, time, cell, and cycle fields.
- **Method:** rolling z-score combined with Isolation Forest and Local Outlier Factor.
- **Key limitations:** source data is not included; anomaly labels are partly derived from a component of the ensemble; thresholds require domain validation.
- **Do not use for:** unvalidated safety shutdowns, warranty decisions, or autonomous battery control.

## Real-estate price forecasting

- **Intended use:** educational regression and ensemble-modeling portfolio project.
- **Data:** tabular residential-property training and test files included in the sector directory.
- **Method:** feature engineering and stacked predictions from linear and gradient-boosting models.
- **Key limitations:** results may not generalize across time or geography; training-set evaluation can be optimistic; sensitive socioeconomic proxies require review.
- **Do not use for:** lending, taxation, insurance, or high-stakes valuation without independent validation and governance.
