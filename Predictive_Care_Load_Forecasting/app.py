
import os
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Predictive Care Load Forecasting",
    page_icon="📊",
    layout="wide"
)

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "cleaned_dataset.csv"
FORECAST_PATH = BASE_DIR / "outputs" / "predictions" / "forecast_results.csv"
MODEL_REPORT_PATH = BASE_DIR / "outputs" / "reports" / "model_comparison.csv"

TARGET = "Children in HHS Care"

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📊 Predictive Forecasting of Care Load & Placement Demand")

st.markdown(
    "### HHS Unaccompanied Alien Children Program"
)

st.caption(
    "Machine Learning | Predictive Analytics | Exploratory Dashboard"
)

st.divider()

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

if not DATA_PATH.exists():
    st.error("Cleaned dataset not found. Please check the GitHub data folder.")
    st.stop()

df = pd.read_csv(DATA_PATH)

if TARGET not in df.columns or "Date" not in df.columns:
    st.error("Required columns are missing from the dataset.")
    st.stop()

df[TARGET] = pd.to_numeric(
    df[TARGET].astype(str).str.replace(",", "", regex=False),
    errors="coerce"
)

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

valid = (
    df.dropna(subset=[TARGET, "Date"])
    .sort_values("Date")
    .copy()
)

if valid.empty:
    st.error("No valid historical records found.")
    st.stop()

last = valid.iloc[-1]

# --------------------------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------------------------

st.subheader("Project Overview")

a, b, c = st.columns(3)

a.metric(
    "Latest HHS Care Load",
    f"{last[TARGET]:,.0f}"
)

b.metric(
    "Latest Date",
    last["Date"].strftime("%d %b %Y")
)

c.metric(
    "Total Records",
    f"{len(valid):,}"
)

st.divider()

# --------------------------------------------------
# HISTORICAL ANALYSIS
# --------------------------------------------------

st.subheader("📈 Historical Data Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Historical HHS Care Load**")

    fig1 = px.line(
        valid,
        x="Date",
        y=TARGET,
        title="Children in HHS Care Over Time"
    )

    fig1.update_layout(
        xaxis_title="Date",
        yaxis_title="Number of Children",
        hovermode="x unified"
    )

    st.plotly_chart(fig1, use_container_width=True)

with col2:
    discharge_col = "Children discharged from HHS Care"

    if discharge_col in valid.columns:

        valid[discharge_col] = pd.to_numeric(
            valid[discharge_col].astype(str).str.replace(",", "", regex=False),
            errors="coerce"
        )

        fig2 = px.line(
            valid,
            x="Date",
            y=discharge_col,
            title="Historical HHS Discharges"
        )

        fig2.update_layout(
            xaxis_title="Date",
            yaxis_title="Number of Discharges",
            hovermode="x unified"
        )

        st.plotly_chart(fig2, use_container_width=True)

    else:
        st.info("Discharge data is not available.")

st.divider()

# --------------------------------------------------
# MODEL PERFORMANCE
# --------------------------------------------------

st.subheader("🤖 Machine Learning Model Performance")

if MODEL_REPORT_PATH.exists():

    results = pd.read_csv(MODEL_REPORT_PATH)

    required_metrics = [
        "Model", "MAE", "RMSE", "R2_Score"
    ]

    if all(col in results.columns for col in required_metrics):

        for col in ["MAE", "RMSE", "R2_Score"]:
            results[col] = pd.to_numeric(
                results[col], errors="coerce"
            )

        results = results.dropna(subset=required_metrics)

        if not results.empty:

            best = results.sort_values(
                "R2_Score", ascending=False
            ).iloc[0]

            st.success(
                f"Best Performing Model: {best['Model']}"
            )

            m1, m2, m3 = st.columns(3)

            m1.metric("Best Model MAE", f"{best['MAE']:.2f}")
            m2.metric("Best Model RMSE", f"{best['RMSE']:.2f}")
            m3.metric("Best Model R²", f"{best['R2_Score']:.4f}")

            st.markdown("**Model Comparison Table**")

            st.dataframe(
                results,
                use_container_width=True,
                hide_index=True
            )

            fig3 = px.bar(
                results,
                x="Model",
                y="MAE",
                color="Model",
                title="Model Comparison - Mean Absolute Error"
            )

            st.plotly_chart(fig3, use_container_width=True)

            fig4 = px.bar(
                results,
                x="Model",
                y="R2_Score",
                color="Model",
                title="Model Comparison - R² Score"
            )

            st.plotly_chart(fig4, use_container_width=True)

    else:
        st.warning("Model comparison report has an unexpected format.")

else:
    st.warning("Model comparison report not found.")

st.divider()

# --------------------------------------------------
# FUTURE FORECAST
# --------------------------------------------------

st.subheader("🔮 Future Care Load Forecast")

if FORECAST_PATH.exists():

    forecast = pd.read_csv(FORECAST_PATH)

    required_forecast_columns = [
        "Date", "Forecast_Care_Load"
    ]

    if all(col in forecast.columns for col in required_forecast_columns):

        forecast["Date"] = pd.to_datetime(
            forecast["Date"], errors="coerce"
        )

        forecast["Forecast_Care_Load"] = pd.to_numeric(
            forecast["Forecast_Care_Load"], errors="coerce"
        )

        forecast = forecast.dropna(
            subset=required_forecast_columns
        ).sort_values("Date")

        st.markdown("**Historical and Forecast Care Load**")

        historical = valid[["Date", TARGET]].rename(
            columns={TARGET: "Children"}
        )

        historical["Series"] = "Historical"

        predicted = forecast[
            ["Date", "Forecast_Care_Load"]
        ].rename(
            columns={"Forecast_Care_Load": "Children"}
        )

        predicted["Series"] = "Forecast"

        combined = pd.concat(
            [historical, predicted],
            ignore_index=True
        )

        fig5 = px.line(
            combined,
            x="Date",
            y="Children",
            color="Series",
            markers=True,
            title="Historical vs Future Forecast"
        )

        fig5.update_layout(
            xaxis_title="Date",
            yaxis_title="Number of Children",
            hovermode="x unified"
        )

        st.plotly_chart(fig5, use_container_width=True)

        st.markdown("**14-Day Forecast Results**")

        st.dataframe(
            forecast,
            use_container_width=True,
            hide_index=True
        )

        csv_data = forecast.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Forecast Results CSV",
            data=csv_data,
            file_name="care_load_forecast.csv",
            mime="text/csv"
        )

    else:
        st.warning("Forecast file has an unexpected format.")

else:
    st.warning("Forecast results not found.")

st.divider()

# --------------------------------------------------
# PROJECT INFORMATION
# --------------------------------------------------

with st.expander("About This Project"):

    st.markdown("""
    **Project:** Predictive Forecasting of Care Load & Placement Demand

    **Dataset:** HHS Unaccompanied Alien Children Program

    **Machine Learning Models:**
    - Random Forest Regressor
    - Gradient Boosting Regressor

    **Technologies:**
    - Python
    - Pandas
    - NumPy
    - Scikit-learn
    - Plotly
    - Streamlit

    **Project Workflow:**
    1. Data collection
    2. Data cleaning
    3. Exploratory data analysis
    4. Feature engineering
    5. Machine learning model development
    6. Model evaluation
    7. Future forecasting
    """)

st.caption(
    "Developed by Saba Pathan | M.Pharm | Machine Learning Project"
)

st.caption(
    "Exploratory estimates only; not official HHS projections "
    "or operational placement advice."
)
