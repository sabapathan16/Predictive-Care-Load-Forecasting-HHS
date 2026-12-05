
import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

print("Forecasting model started")

# 1. Load dataset
file_path = "data/feature_engineered_dataset.csv"
df = pd.read_csv(file_path)

print("Dataset loaded successfully")

# 2. Prepare data
df["Date"] = pd.to_datetime(df["Date"])
df =df.sort_values("Date")


target = "Children in HHS Care"

df = df.sort_values("Date").reset_index(drop=True)

# Convert target values from text to numeric
df[target] = pd.to_numeric(
    df[target].astype(str).str.replace(",", "", regex=False),
    errors="coerce"
)

# Remove missing target values
df = df.dropna(subset=[target])

print("Target column converted to numeric successfully")
print("Target data type:", df[target].dtype)


# 3. Create forecasting features
df["Lag_1"] = df[target].shift(1)
df["Lag_7"] = df[target].shift(7)
df["Lag_14"] = df[target].shift(14)

df["Rolling_Mean_7"] = df[target].shift(1).rolling(7).mean()
df["Rolling_Mean_14"] = df[target].shift(1).rolling(14).mean()

df["Rolling_Variance_7"] = (
    df[target].shift(1).rolling(7).var()
)

df["Day_of_Week"] = df["Date"].dt.dayofweek
df["Month"] = df["Date"].dt.month
df["Day_of_Year"] = df["Date"].dt.dayofyear

features = [
    "Lag_1",
    "Lag_7",
    "Lag_14",
    "Rolling_Mean_7",
    "Rolling_Mean_14",
    "Rolling_Variance_7",
    "Day_of_Week",
    "Month",
    "Day_of_Year"
]

# 4. Prepare training data
ready = df.dropna(subset=features + [target]).copy()

if len(ready) < 30:
    raise ValueError("Not enough data for forecasting. Need at least 30 usable records.")

X = ready[features]
y = ready[target]

split = int(len(ready) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# 5. Train forecasting models
models = {
    "Random Forest": RandomForestRegressor(
        n_estimators=200,
        random_state=42,
        min_samples_leaf=2
    ),

    "Gradient Boosting": GradientBoostingRegressor(
        random_state=42
    )
}

results = []
trained_models = {}

for name, model in models.items():

    print("\nTraining:", name)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, predictions)

    results.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2_Score": r2
    })

    trained_models[name] = model

    print(name, "training completed")

# 6. Select best model
scores = pd.DataFrame(results).sort_values("MAE")

best_name = scores.iloc[0]["Model"]
best_model = trained_models[best_name]

print("\nMODEL COMPARISON")
print(scores.to_string(index=False))

print("\nBest model:", best_name)

# 7. Save actual vs predicted results
os.makedirs("outputs/predictions", exist_ok=True)
os.makedirs("outputs/reports", exist_ok=True)
os.makedirs("outputs/models", exist_ok=True)
os.makedirs("outputs/graphs", exist_ok=True)

test_results = pd.DataFrame({
    "Date": ready["Date"].iloc[split:].values,
    "Actual": y_test.values,
    "Predicted": best_model.predict(X_test)
})

test_results.to_csv(
    "outputs/predictions/test_predictions.csv",
    index=False
)

# 8. Generate future 14-day forecast
history = df[target].astype(float).tolist()
last_date = df["Date"].max()

future_results = []

for step in range(1, 15):

    future_date = last_date + pd.Timedelta(days=step)

    values = {
        "Lag_1": history[-1],
        "Lag_7": history[-7],
        "Lag_14": history[-14],
        "Rolling_Mean_7": np.mean(history[-7:]),
        "Rolling_Mean_14": np.mean(history[-14:]),
        "Rolling_Variance_7": np.var(history[-7:], ddof=1),
        "Day_of_Week": future_date.dayofweek,
        "Month": future_date.month,
        "Day_of_Year": future_date.dayofyear
    }

    input_data = pd.DataFrame([values])

    forecast_value = max(
        0,
        float(best_model.predict(input_data[features])[0])
    )

    history.append(forecast_value)

    future_results.append({
        "Date": future_date,
        "Forecast_Care_Load": forecast_value
    })

forecast = pd.DataFrame(future_results)

forecast.to_csv(
    "outputs/predictions/forecast_results.csv",
    index=False
)

# 9. Save model comparison
scores.to_csv(
    "outputs/reports/model_comparison.csv",
    index=False
)

# 10. Save trained model
joblib.dump(
    best_model,
    "outputs/models/best_forecasting_model.pkl"
)

# 11. Generate forecasting graph
plt.figure(figsize=(12, 6))

plt.plot(
    test_results["Date"],
    test_results["Actual"],
    label="Actual Care Load"
)

plt.plot(
    test_results["Date"],
    test_results["Predicted"],
    label="Predicted Care Load"
)

plt.plot(
    forecast["Date"],
    forecast["Forecast_Care_Load"],
    label="Future Forecast",
    linestyle="--"
)

plt.xlabel("Date")
plt.ylabel("Children in HHS Care")
plt.title("Predictive Care Load Forecasting")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "outputs/graphs/forecasting_graph.png"
)

plt.close()

print("\nFUTURE 14-DAY FORECAST")
print(forecast.to_string(index=False))

print("\nForecasting graph saved successfully")
print("Predictions saved successfully")
print("Model comparison saved successfully")
print("Best model saved successfully")

print("\nFORECASTING MODEL COMPLETED SUCCESSFULLY!")
