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

---

##  Project Structure
├── data/ # Raw & processed datasets
│  ├──data_imputed.xlsx #imputed data
│  └── used_cars_UK.csv #Raw data
│
├── notebooks/ # Analytical work
│ ├── EDA.ipynb # Market exploration & visualization
│ ├── Regression.ipynb # Price prediction models
│ └── Classification.ipynb # Previous owner count classifier
│
├── src/
│ └── cleaning.py # Data cleaning functions
│ 
│
├── tests/
│ └── test_cleaning.py # Unit tests (pytest)
│
├── app.py # Streamlit web app
├── cars_price_model.pkl # Final CatBoost model (saved)
│── cars_owners_clf.pkl # Classification random forest model
│
├── raport_pl.pdf # Polish full report
├── raport_eng.pdf # English full report
│
├── requirements.txt
└── README.md

##  Key Methods & Techniques

| Area | Techniques Used |
|------|----------------|
| **Data Cleaning** | String parsing, unit conversion, outlier removal, duplicate control |
| **Feature Engineering** | Age binning, rare-category grouping, Yeo-Johnson scaling |
| **Modeling (Regression)** | Linear Regression, PolyReg, ElasticNet, Random Forest, **CatBoost** |
| **Modeling (Classification)** | Logistic Regression, CatBoostClassifier |
| **Evaluation** | RMSE, MAE, F1-score, Confusion Matrix, Learning Curves |
| **Explainability** | **SHAP feature importance** for CatBoost |

