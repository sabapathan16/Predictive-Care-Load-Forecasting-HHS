# Predictive Forecasting of Care Load & Placement Demand

## First: add your CSV
Copy `HHS_Unaccompanied_Alien_Children_Program.csv` into the `data` folder.

## Open and run in VS Code
1. Extract this ZIP.
2. In VS Code choose **File → Open Folder** and select `Predictive_Care_Load_Forecasting`.
3. Choose **Terminal → New Terminal**.
4. Install packages:
   `python -m pip install -r requirements.txt`
   If needed, use `py -m pip install -r requirements.txt`.
5. Run the analysis: `python main.py`
6. Start the dashboard: `python -m streamlit run app.py`

The project checks expected CSV headers and prints the headers it finds if something does not match.
Forecasts are exploratory estimates, not official HHS projections or operational advice.
