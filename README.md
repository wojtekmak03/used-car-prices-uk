# Used Car Prices in Great Britain  
**Data-Driven Analysis, Price Prediction & Owner Count Classification**



**Author:** *Wojciech Makowski*  
**Dataset:** Autotrader UK (Kaggle)  
**Stack:** Python · Scikit-Learn · CatBoost · Pandas · Streamlit

---

## Project Goals

1. Perform **exploratory analysis** of the UK used-car market  
2. Build a **price prediction model** (regression)
3. Build a **classification model** predicting **previous owner count**
4. Deploy a **web application** for live car price estimation

```text
.
├── data/
│   ├── data_imputed.xlsx
│   └── used_cars_UK.csv
│
├── notebooks/
│   ├── EDA.ipynb
│   ├── Regression.ipynb
│   └── Classification.ipynb
│
├── src/
│   └── cleaning.py
│
├── tests/
│   └── test_cleaning.py
│
├── app.py
├── cars_price_model.pkl
├── cars_owners_clf.pkl
│
├── raport_pl.pdf
├── raport_eng.pdf
│
├── requirements.txt
└── README.md
```






##  Key Methods & Techniques

| Area | Techniques Used |
|------|----------------|
| **Data Cleaning** | String parsing, unit conversion, outlier removal, duplicate control |
| **Feature Engineering** | Age binning, rare-category grouping, Yeo-Johnson scaling |
| **Modeling (Regression)** | Linear Regression, PolyReg, ElasticNet, Random Forest, **CatBoost** |
| **Modeling (Classification)** | Logistic Regression, CatBoostClassifier |
| **Evaluation** | RMSE, MAE, F1-score, Confusion Matrix, Learning Curves |
| **Explainability** | **SHAP feature importance** for CatBoost |


