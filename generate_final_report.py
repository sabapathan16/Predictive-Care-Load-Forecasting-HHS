
import os
import pandas as pd
from datetime import date

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    Image,
    KeepTogether
)
from reportlab.lib.utils import ImageReader


# --------------------------------
# 1. CREATE OUTPUT DIRECTORY
# --------------------------------

os.makedirs("outputs/reports", exist_ok=True)

pdf_path = "outputs/reports/Final_Project_Report.pdf"

doc = SimpleDocTemplate(
    pdf_path,
    pagesize=A4,
    rightMargin=40,
    leftMargin=40,
    topMargin=45,
    bottomMargin=45
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "ProjectTitle",
    parent=styles["Title"],
    fontSize=22,
    leading=28,
    alignment=TA_CENTER,
    textColor=colors.darkblue
)

subtitle_style = ParagraphStyle(
    "Subtitle",
    parent=styles["Heading2"],
    alignment=TA_CENTER,
    fontSize=13
)

heading_style = ParagraphStyle(
    "SectionHeading",
    parent=styles["Heading2"],
    textColor=colors.darkblue,
    spaceBefore=12,
    spaceAfter=8
)

body_style = ParagraphStyle(
    "Body",
    parent=styles["BodyText"],
    fontSize=9.5,
    leading=15,
    spaceAfter=8
)

caption_style = ParagraphStyle(
    "GraphCaption",
    parent=styles["BodyText"],
    alignment=TA_CENTER,
    fontSize=9,
    textColor=colors.grey
)

story = []


# --------------------------------
# 2. HELPER FUNCTIONS
# --------------------------------

def add_heading(text):
    story.append(Paragraph(text, heading_style))
    story.append(Spacer(1, 5))


def add_paragraph(text):
    story.append(Paragraph(text, body_style))


def add_graph(title, path):
    if os.path.exists(path):
        add_heading(title)

        image_reader = ImageReader(path)
        image_width, image_height = image_reader.getSize()

        max_width = 6.8 * inch
        max_height = 4.0 * inch

        scale = min(
            max_width / image_width,
            max_height / image_height
        )

        graph = Image(
            path,
            width=image_width * scale,
            height=image_height * scale
        )

        story.append(graph)
        story.append(Spacer(1, 8))
    else:
        add_paragraph(
            "Graph not found: " + path
        )


def add_table(data):
    table = Table(
        data,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 6),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    story.append(table)
    story.append(Spacer(1, 12))


# --------------------------------
# 3. COVER PAGE
# --------------------------------

story.append(Spacer(1, 110))

story.append(Paragraph(
    "PREDICTIVE CARE LOAD FORECASTING",
    title_style
))

story.append(Spacer(1, 20))

story.append(Paragraph(
    "A Machine Learning Based Forecasting Project",
    subtitle_style
))

story.append(Spacer(1, 45))

story.append(Paragraph(
    "PROJECT REPORT",
    subtitle_style
))

story.append(Spacer(1, 15))

story.append(Paragraph(
    "Prepared using Python, Data Analysis and Machine Learning",
    ParagraphStyle(
        "CoverText",
        parent=body_style,
        alignment=TA_CENTER
    )
))

story.append(Spacer(1, 30))

story.append(Paragraph(
    "Report Generated: " + date.today().strftime("%d %B %Y"),
    ParagraphStyle(
        "CoverDate",
        parent=body_style,
        alignment=TA_CENTER
    )
))

story.append(PageBreak())


# --------------------------------
# 4. INTRODUCTION
# --------------------------------

add_heading("1. Introduction")

add_paragraph(
    "Predictive Care Load Forecasting is a machine learning "
    "project designed to analyze historical data related to "
    "children in the care system and forecast future care-load "
    "trends. The project uses Python, data analysis and machine "
    "learning algorithms to generate predictions."
)


# --------------------------------
# 5. PROBLEM STATEMENT
# --------------------------------

add_heading("2. Problem Statement")

add_paragraph(
    "Understanding changes in the number of children in care "
    "is important for planning resources and monitoring demand. "
    "This project applies forecasting techniques to historical "
    "data to estimate future care-load values."
)


# --------------------------------
# 6. OBJECTIVES
# --------------------------------

add_heading("3. Project Objectives")

add_paragraph(
    "• Analyze historical care-load data.<br/>"
    "• Clean and preprocess the dataset.<br/>"
    "• Perform exploratory data analysis.<br/>"
    "• Develop machine learning forecasting models.<br/>"
    "• Compare Random Forest and Gradient Boosting.<br/>"
    "• Generate a 14-day future forecast."
)


# --------------------------------
# 7. DATASET DESCRIPTION
# --------------------------------

add_heading("4. Dataset Description")

add_paragraph(
    "The dataset contains historical information about children "
    "apprehended and placed in CBP custody, children in CBP custody, "
    "children transferred out of CBP custody, children in HHS care "
    "and children discharged from HHS care."
)

add_paragraph(
    "The target variable selected for forecasting is "
    "'Children in HHS Care'."
)


# --------------------------------
# 8. DATA PREPROCESSING
# --------------------------------

add_heading("5. Data Preprocessing")

add_paragraph(
    "The dataset was loaded using Pandas. Date values were "
    "converted into datetime format, and the target variable "
    "was converted into numeric format. Missing values were "
    "handled before model training."
)


# --------------------------------
# 9. EDA
# --------------------------------

add_heading("6. Exploratory Data Analysis")

add_paragraph(
    "Exploratory Data Analysis was performed to understand "
    "the dataset, identify missing values, study numeric "
    "distributions and examine yearly trends."
)

story.append(PageBreak())

add_graph(
    "6.1 Missing Values Analysis",
    "outputs/graphs/missing_values.png"
)

add_graph(
    "6.2 Numeric Distributions",
    "outputs/graphs/numeric_distributions.png"
)

add_graph(
    "6.3 Yearly Trend Analysis",
    "outputs/graphs/yearly_trend.png"
)

story.append(PageBreak())


# --------------------------------
# 10. FEATURE ENGINEERING
# --------------------------------

add_heading("7. Feature Engineering")

add_paragraph(
    "Date-based features such as year, month, quarter and "
    "day of the week were created. Historical lag and rolling "
    "features were also used by the forecasting model."
)


# --------------------------------
# 11. MACHINE LEARNING
# --------------------------------

add_heading("8. Machine Learning Models")

add_paragraph(
    "Two regression algorithms were trained and evaluated:"
    "<br/>1. Random Forest Regressor"
    "<br/>2. Gradient Boosting Regressor"
)

add_paragraph(
    "The dataset was divided chronologically into training "
    "and testing records to evaluate model performance."
)


# --------------------------------
# 12. MODEL EVALUATION
# --------------------------------

add_heading("9. Model Evaluation")

metrics_path = "outputs/reports/model_comparison.csv"

if os.path.exists(metrics_path):

    metrics_df = pd.read_csv(metrics_path)

    table_data = [
        [str(col) for col in metrics_df.columns]
    ]

    for _, row in metrics_df.iterrows():
        table_data.append([
            str(value) for value in row.tolist()
        ])

    add_table(table_data)

add_paragraph(
    "Random Forest achieved an MAE of approximately 69.77, "
    "an RMSE of approximately 90.23 and an R-squared score "
    "of approximately 0.7375. Gradient Boosting achieved "
    "an MAE of approximately 72.76 and an RMSE of approximately "
    "93.79. Random Forest was selected as the best-performing "
    "model based on the reported test metrics."
)


# --------------------------------
# 13. FUTURE FORECAST
# --------------------------------

add_heading("10. Future Forecast")

add_paragraph(
    "The selected Random Forest model generated a 14-day "
    "forecast based on the historical dataset. The forecast "
    "dates range from 22 December 2025 to 4 January 2026. "
    "These dates represent the forecast horizon relative "
    "to the available historical data."
)

forecast_path = "outputs/predictions/forecast_results.csv"

if os.path.exists(forecast_path):

    forecast_df = pd.read_csv(forecast_path)

    table_data = [
        [str(col) for col in forecast_df.columns]
    ]

    for _, row in forecast_df.iterrows():
        table_data.append([
            str(value) for value in row.tolist()
        ])

    add_table(table_data)

add_graph(
    "10.1 Forecasting Results Graph",
    "outputs/graphs/forecasting_graph.png"
)

story.append(PageBreak())


# --------------------------------
# 14. CONCLUSION
# --------------------------------

add_heading("11. Conclusion")

add_paragraph(
    "The project successfully developed a machine learning "
    "workflow for predictive care-load forecasting. Data "
    "preprocessing, exploratory analysis, feature engineering "
    "and model evaluation were completed. Random Forest "
    "performed better than Gradient Boosting on the reported "
    "test metrics and was selected for generating the "
    "14-day forecast."
)


# --------------------------------
# 15. FUTURE SCOPE
# --------------------------------

add_heading("12. Future Scope")

add_paragraph(
    "Future improvements may include testing additional "
    "forecasting algorithms, validating performance on newer "
    "data, incorporating external factors and monitoring "
    "forecast accuracy over time. The model can also be "
    "improved by evaluating longer historical periods and "
    "checking the effect of missing dates."
)


# --------------------------------
# 16. GENERATE PDF
# --------------------------------

doc.build(story)

print("------------------------------------")
print("FINAL PROJECT REPORT GENERATED!")
print("------------------------------------")
print("PDF Location:", pdf_path)
print("Graphs included when available.")
print("Report generation completed successfully.")
