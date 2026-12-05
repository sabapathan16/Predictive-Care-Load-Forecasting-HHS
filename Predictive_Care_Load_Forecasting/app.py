import os
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="UAC Care Load Forecast", layout="wide")
st.title("Predictive Forecasting of Care Load & Placement Demand")
st.caption("HHS Unaccompanied Alien Children Program — exploratory dashboard")
clean_path = "data/cleaned_dataset.csv"
forecast_path = "outputs/predictions/forecast_results.csv"
if not os.path.exists(clean_path):
    st.warning("Cleaned data not found. Run `python main.py` in the VS Code terminal.")
    st.stop()
df = pd.read_csv(clean_path, parse_dates=["Date"])
target = "Children in HHS Care"

# Convert comma-formatted values into numeric values
df[target] = pd.to_numeric(
    df[target].astype(str).str.replace(",", "", regex=False),
    errors="coerce"
)

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

valid = (
    df.dropna(subset=[target, "Date"])
    .sort_values("Date")
)
last = valid.iloc[-1]
a, b, c = st.columns(3)
a.metric("Latest HHS care load", f"{last[target]:,.0f}")
b.metric("Latest date", last.Date.strftime("%d %b %Y"))
c.metric("Records", f"{len(df):,}")
st.subheader("Historical HHS care load")
st.plotly_chart(px.line(df, x="Date", y=target), use_container_width=True)
st.subheader("Historical HHS discharges")
st.plotly_chart(px.line(df, x="Date", y="Children discharged from HHS Care"), use_container_width=True)
if os.path.exists(forecast_path):
    forecast = pd.read_csv(forecast_path, parse_dates=["Date"])
    hist = df[["Date", target]].rename(columns={target: "Children"})
    hist["Series"] = "Historical"
    pred = forecast.rename(columns={"Forecast_Care_Load": "Children"})
    pred["Series"] = "Forecast"
    combined = pd.concat([hist, pred], ignore_index=True)
    st.subheader("Historical and forecast care load")
    st.plotly_chart(px.line(combined, x="Date", y="Children", color="Series"), use_container_width=True)
else:
    st.info("Run `python main.py` to generate the forecast.")
st.caption("Exploratory estimates only; not official HHS projections or operational placement advice.")
