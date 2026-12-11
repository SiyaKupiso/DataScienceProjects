"""Interactive dashboard for historical automobile sales analysis.

Run locally:
    pip install -r requirements.txt
    python app.py
"""

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

DATA_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv"
)

REQUIRED_COLUMNS = {
    "Year", "Month", "Recession", "Vehicle_Type",
    "Automobile_Sales", "Advertising_Expenditure", "unemployment_rate",
}


def load_data(url: str = DATA_URL) -> pd.DataFrame:
    """Load the course dataset and validate the fields used by the dashboard."""
    frame = pd.read_csv(url)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    numeric_columns = [
        "Year", "Month", "Recession", "Automobile_Sales",
        "Advertising_Expenditure", "unemployment_rate",
    ]
    for column in numeric_columns:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")

    frame = frame.dropna(subset=["Year", "Month", "Automobile_Sales"])
    frame["Year"] = frame["Year"].astype(int)
    frame["Month"] = frame["Month"].astype(int)
    return frame


data = load_data()
AVAILABLE_YEARS = sorted(data["Year"].unique().tolist())

app = Dash(__name__)
app.title = "Automobile Sales Analytics Dashboard"

PAGE_STYLE = {
    "fontFamily": "Arial, sans-serif",
    "maxWidth": "1200px",
    "margin": "0 auto",
    "padding": "24px",
    "color": "#24313f",
}
CARD_STYLE = {
    "backgroundColor": "#ffffff",
    "border": "1px solid #e4e8ec",
    "borderRadius": "8px",
    "padding": "12px",
    "flex": "1 1 480px",
    "minWidth": "320px",
}

app.layout = html.Div(
    style=PAGE_STYLE,
    children=[
        html.H1(
            "Automobile Sales Analytics Dashboard",
            style={"textAlign": "center", "marginBottom": "8px"},
        ),
        html.P(
            "Explore historical sales patterns across years and recession periods.",
            style={"textAlign": "center", "color": "#657383"},
        ),
        html.Div(
            [
                html.Label("Report type", htmlFor="dropdown-statistics"),
                dcc.Dropdown(
                    id="dropdown-statistics",
                    options=[
                        {"label": "Yearly Statistics", "value": "Yearly Statistics"},
                        {
                            "label": "Recession Period Statistics",
                            "value": "Recession Period Statistics",
                        },
                    ],
                    value="Yearly Statistics",
                    clearable=False,
                ),
            ],
            style={"margin": "20px 0"},
        ),
        html.Div(
            [
                html.Label("Year", htmlFor="select-year"),
                dcc.Dropdown(
                    id="select-year",
                    options=[{"label": year, "value": year} for year in AVAILABLE_YEARS],
                    value=AVAILABLE_YEARS[-1] if AVAILABLE_YEARS else None,
                    clearable=False,
                    disabled=False,
                ),
            ],
            style={"maxWidth": "320px", "marginBottom": "24px"},
        ),
        html.Div(
            id="output-container",
            style={"display": "flex", "flexWrap": "wrap", "gap": "16px"},
        ),
    ],
)


def chart_card(figure):
    """Wrap a Plotly figure in a consistent responsive card."""
    return html.Div(dcc.Graph(figure=figure), style=CARD_STYLE)


@app.callback(
    Output("select-year", "disabled"),
    Input("dropdown-statistics", "value"),
)
def toggle_year_dropdown(report_type):
    """Enable year selection only for the yearly report."""
    return report_type != "Yearly Statistics"


@app.callback(
    Output("output-container", "children"),
    Input("dropdown-statistics", "value"),
    Input("select-year", "value"),
)
def update_dashboard(report_type, selected_year):
    """Build the four charts for the selected report."""
    if report_type == "Recession Period Statistics":
        report_data = data.loc[data["Recession"] == 1].copy()
        if report_data.empty:
            return html.P("No recession-period records are available.")

        yearly_sales = (
            report_data.groupby("Year", as_index=False)["Automobile_Sales"]
            .mean()
            .sort_values("Year")
        )
        vehicle_sales = (
            report_data.groupby("Vehicle_Type", as_index=False)["Automobile_Sales"]
            .mean()
            .sort_values("Automobile_Sales", ascending=False)
        )
        advertising = report_data.groupby(
            "Vehicle_Type", as_index=False
        )["Advertising_Expenditure"].sum()
        unemployment = (
            report_data.groupby(
                ["unemployment_rate", "Vehicle_Type"], as_index=False
            )["Automobile_Sales"]
            .mean()
            .sort_values("unemployment_rate")
        )

        figures = [
            px.line(
                yearly_sales, x="Year", y="Automobile_Sales", markers=True,
                title="Average Automobile Sales During Recession Periods",
                labels={"Automobile_Sales": "Average sales"},
            ),
            px.bar(
                vehicle_sales, x="Vehicle_Type", y="Automobile_Sales",
                title="Average Sales by Vehicle Type During Recessions",
                labels={"Automobile_Sales": "Average sales"},
            ),
            px.pie(
                advertising, names="Vehicle_Type", values="Advertising_Expenditure",
                title="Advertising Expenditure Share by Vehicle Type",
            ),
            px.line(
                unemployment, x="unemployment_rate", y="Automobile_Sales",
                color="Vehicle_Type", markers=True,
                title="Automobile Sales Across Unemployment Rates",
                labels={
                    "unemployment_rate": "Unemployment rate",
                    "Automobile_Sales": "Average sales",
                },
            ),
        ]
        return [chart_card(figure) for figure in figures]

    if report_type == "Yearly Statistics" and selected_year is not None:
        year_data = data.loc[data["Year"] == selected_year].copy()
        if year_data.empty:
            return html.P(f"No records are available for {selected_year}.")

        yearly_trend = (
            data.groupby("Year", as_index=False)["Automobile_Sales"]
            .mean()
            .sort_values("Year")
        )
        monthly_sales = (
            year_data.groupby("Month", as_index=False)["Automobile_Sales"]
            .sum()
            .sort_values("Month")
        )
        vehicle_sales = (
            year_data.groupby("Vehicle_Type", as_index=False)["Automobile_Sales"]
            .mean()
            .sort_values("Automobile_Sales", ascending=False)
        )
        advertising = year_data.groupby(
            "Vehicle_Type", as_index=False
        )["Advertising_Expenditure"].sum()

        figures = [
            px.line(
                yearly_trend, x="Year", y="Automobile_Sales", markers=True,
                title="Average Automobile Sales by Year",
                labels={"Automobile_Sales": "Average sales"},
            ),
            px.line(
                monthly_sales, x="Month", y="Automobile_Sales", markers=True,
                title=f"Total Monthly Automobile Sales — {selected_year}",
                labels={"Automobile_Sales": "Total sales"},
            ),
            px.bar(
                vehicle_sales, x="Vehicle_Type", y="Automobile_Sales",
                title=f"Average Sales by Vehicle Type — {selected_year}",
                labels={"Automobile_Sales": "Average sales"},
            ),
            px.pie(
                advertising, names="Vehicle_Type", values="Advertising_Expenditure",
                title=f"Advertising Expenditure by Vehicle Type — {selected_year}",
            ),
        ]
        return [chart_card(figure) for figure in figures]

    return html.P("Select a report type to display the dashboard.")


if __name__ == "__main__":
    app.run(debug=False)
