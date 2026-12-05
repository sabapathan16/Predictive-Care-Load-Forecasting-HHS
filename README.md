# Predictive Care Load Forecasting Using Machine Learning

**A Machine Learning Project for Forecasting Children in HHS Care**

## 🚀 Live Demo

Explore the deployed dashboard:

[Open Predictive Care Load Forecasting Dashboard](https://predictive-care-load-forecasting-hhs-dbgspgaeqkv4dzdkfrpxhk.streamlit.app/)


## 1. Project Overview

This project focuses on analyzing historical data from the U.S. Department of Health and Human Services (HHS) Unaccompanied Alien Children Program to forecast future care-load requirements.

Machine learning techniques are used to identify historical patterns, evaluate forecasting performance, and predict the number of children in HHS care.

The project aims to support data-driven planning and resource management through predictive analytics.

## 2. Problem Statement

Managing care capacity requires understanding changes in the number of children entering and leaving the HHS care system.

This project uses historical data and machine learning models to estimate future care-load levels and support better planning.

## 3. Project Objectives

- Analyze historical HHS care-load data.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Develop meaningful time-based features.
- Train and compare machine learning models.
- Evaluate model performance using standard metrics.
- Generate future care-load predictions.
- Visualize forecasting results.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning |
| Joblib | Model serialization |
| VS Code | Development environment |
| Git & GitHub | Version control |

## 5. Dataset Description

**Dataset:** HHS Unaccompanied Alien Children Program

The dataset includes historical information such as:

- Date
- Children apprehended and placed in CBP custody
- Children in CBP custody
- Children transferred out of CBP custody
- Children in HHS care
- Children discharged from HHS care

**Target Variable:** `Children in HHS Care`

## 6. Project Workflow

1. Dataset loading and inspection
2. Data cleaning and preprocessing
3. Exploratory Data Analysis
4. Feature engineering
5. Model training
6. Model comparison and evaluation
7. Future forecasting
8. Visualization and report generation

## 7. Machine Learning Models

Two machine learning algorithms were developed and evaluated:

- Random Forest Regressor
- Gradient Boosting Regressor

## 8. Model Evaluation Results

The models were evaluated using MAE, MSE, RMSE, and R² Score.

| Evaluation Metric | Random Forest | Gradient Boosting |
|---|---:|---:|
| MAE | 69.77 | 72.76 |
| MSE | 8142.15 | 8796.86 |
| RMSE | 90.23 | 93.79 |
| R² Score | 0.7375 | 0.7164 |

**Best Performing Model: Random Forest Regressor**

Random Forest achieved the lower error values and higher R² score among the two evaluated models.

## 9. Forecasting Results

The selected Random Forest model generated a 14-day forecast based on the available historical dataset.

The forecast horizon in the current output covers:

**22 December 2025 – 4 January 2026**

The predictions are saved in:

`outputs/predictions/forecast_results.csv`

Note: These dates represent the forecast generated from the historical dataset, not a live forecast for the current date.

## 10. Project Visualizations

The project generates the following visualizations:

- Missing Values Analysis
- Numeric Distributions
- Yearly Trend Analysis
- Forecasting Results Graph

These visualizations are available in:

`outputs/graphs/`

## 11. Project Structure

```text
Predictive_Care_Load_Forecasting/
│
├── data/
│   ├── HHS_Unaccompanied_Alien_Children_Program.csv
│   ├── cleaned_dataset.csv
│   └── feature_engineered_dataset.csv
│
├── outputs/
│   ├── graphs/
│   ├── models/
│   ├── predictions/
│   └── reports/
│
├── data_cleaning.py
├── dataset_check.py
├── eda.py
├── feature_engineering.py
├── forecasting_models.py
├── generate_final_report.py
├── main.py
├── model_evaluation.py
├── time_series.py
├── requirements.txt
└── README.md
```

## 12. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/sabapathan16/Predictive-Care-Load-Forecasting-HHS.git
```

### Step 2: Open the project folder

```bash
cd Predictive-Care-Load-Forecasting-HHS
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the project

```bash
python main.py
```

To run the forecasting models separately:

```bash
python forecasting_models.py
```

## 13. Project Outputs

The project generates:

- Cleaned and feature-engineered datasets
- Data analysis graphs
- Trained Random Forest model
- Forecast predictions
- Model comparison report
- Final PDF project report

## 14. Future Scope

- Experiment with advanced time-series forecasting algorithms.
- Incorporate additional historical and external variables.
- Improve forecasting accuracy through hyperparameter tuning.
- Develop an interactive dashboard using Streamlit.
- Enable updated forecasting with newly available data.

## 15. Conclusion

This project demonstrates how machine learning can be applied to historical healthcare-related operational data to identify trends and forecast future care-load requirements.

The Random Forest Regressor achieved the best performance among the evaluated models, with an R² score of approximately 0.7375.

The project provides practical experience in Python programming, data preprocessing, exploratory data analysis, feature engineering, machine learning, model evaluation, and predictive analytics.

---

**Developed by:** Saba Pathan  
**Qualification:** Master of Pharmacy (M.Pharm)  
**Project Domain:** Machine Learning | Predictive Analytics | Data Science

**GitHub Repository:**  
https://github.com/sabapathan16/Predictive-Care-Load-Forecasting-HHS
