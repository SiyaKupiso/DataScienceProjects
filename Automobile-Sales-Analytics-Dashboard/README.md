# Automobile Sales Analytics Dashboard

An interactive Python dashboard for exploring historical automobile sales, vehicle-category performance, advertising expenditure and unemployment patterns across yearly and recession-period views.

## Business problem and objective

Automobile sales teams and business analysts need to understand how sales performance differs over time, across vehicle categories and during periods of economic contraction. This project uses a historical course dataset to organise those measures into an interactive reporting interface.

The objective is to make it easier to explore:
- How automobile sales change across the available years.
- How monthly sales vary within a selected year.
- How average sales differ across vehicle categories.
- How advertising expenditure is distributed across vehicle categories.
- How the same measures appear in records marked as recession periods.
- How recorded sales vary across unemployment-rate observations.

This is a descriptive analysis. The dashboard supports exploration of patterns in the supplied data; it does not establish that recessions, unemployment or advertising expenditure caused changes in sales.

## Reports and business questions

### Yearly Statistics

The user selects a year and reviews four visualisations:

| Visualisation | Measure and aggregation | Analytical question |
|---|---|---|
| Yearly sales trend | Mean automobile sales grouped by year across the full dataset | How does the annual average change over the available period? |
| Monthly sales | Sum of automobile sales grouped by month for the selected year | Which months have higher or lower recorded sales? |
| Sales by vehicle type | Mean automobile sales grouped by vehicle type for the selected year | Which vehicle categories have higher average sales? |
| Advertising expenditure | Sum of advertising expenditure grouped by vehicle type for the selected year | How is annual advertising expenditure distributed across categories? |

### Recession Period Statistics

The recession report filters the dataset to records where the recession indicator equals 1. It displays:

| Visualisation | Measure and aggregation | Analytical question |
|---|---|---|
| Recession-period sales trend | Mean automobile sales grouped by year | How does average sales vary across recession years? |
| Sales by vehicle type | Mean automobile sales grouped by vehicle type | Which categories have higher average sales in recession records? |
| Advertising expenditure share | Sum of advertising expenditure grouped by vehicle type | How is advertising expenditure allocated across categories in recession records? |
| Sales and unemployment | Mean automobile sales grouped by unemployment rate and vehicle type | How do recorded sales levels vary across unemployment-rate observations for each category? |

The unemployment chart is an association-oriented descriptive view. It should not be interpreted as a causal estimate or as evidence that unemployment alone explains sales movements.

## Dataset

The project uses the automobile sales CSV hosted by IBM Skills Network:

[Dataset source](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv)

The application downloads the CSV when it starts, so an internet connection and continued availability of the source URL are required.

The source dataset is part of IBM Skills Network data-visualisation coursework. This portfolio project reorganises and documents the dashboard application; the original dataset and learning context are attributed to their source.

## Methodology

1. **Load the data:** Pandas reads the CSV from the published dataset URL.
2. **Validate the schema:** the application checks that the columns required by the dashboard are present and reports missing required column names.
3. **Convert numeric fields:** year, month, recession indicator, automobile sales, advertising expenditure and unemployment rate are converted to numeric values.
4. **Handle essential missing values:** rows missing year, month or automobile sales are excluded; year and month are then converted to integers. Other missing values are not comprehensively imputed in the current implementation.
5. **Prepare report datasets:** Pandas filters records by selected year or recession indicator and groups records to calculate sums or means, depending on the chart's business measure.
6. **Visualise results:** Plotly Express creates line, bar and pie charts.
7. **Enable interaction:** Dash callbacks connect the report-type and year dropdowns to the displayed charts. The year selector is disabled for the recession report.

## Technology

- **Python** — application logic and data processing.
- **Pandas** — CSV loading, filtering, grouping and aggregation.
- **Plotly Express** — interactive line, bar and pie charts.
- **Dash** — web application layout, dropdown controls and callbacks.

## Run the application locally

### 1. Clone the portfolio repository

```bash
git clone https://github.com/SiyaKupiso/DataScienceProjects.git
cd DataScienceProjects/Automobile-Sales-Analytics-Dashboard
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Start the dashboard

```bash
python app.py
```

Open the local URL printed in the terminal. The default Dash address is usually http://127.0.0.1:8050/.

## Repository structure

```text
Automobile-Sales-Analytics-Dashboard/
├── app.py
├── README.md
└── requirements.txt
```

## Interpretation and limitations

- The dashboard describes the supplied historical course dataset; it is not a live automobile-market reporting system.
- The annual trend uses the mean of the sales field by year, while the monthly chart uses the sum by month. These measures answer different questions and should not be compared as if they were the same metric.
- Vehicle-type charts use average sales, whereas advertising charts use total expenditure.
- The recession report is based on the dataset's recession indicator. The project does not independently define or validate recession periods.
- The unemployment visualisation groups average sales by unemployment-rate value and vehicle type. It does not control for other factors and cannot establish causation.
- Rows missing year, month or automobile sales are removed. The current application does not apply a complete missing-data strategy to every field used in all visualisations.
- The dashboard depends on an external CSV URL. A future improvement would allow a local dataset path and record a dataset snapshot or retrieval date for more stable reproduction.

## Future improvements

- Add automated tests for schema validation and aggregation logic.
- Add explicit data-quality summaries, including missing-value counts for all dashboard fields.
- Add KPI cards with clearly defined measures and units.
- Add downloadable filtered summary data.
- Add a local dataset option and tested dependency versions.
- Publish verified screenshots of both report modes after capturing them from the current repository version.

## Attribution

This project is based on an IBM Skills Network data-visualisation learning assignment. The coursework origin and original dataset are acknowledged; the repository presents the application as a documented portfolio project.

## Author

**Siyabonga Kupiso**

- [GitHub](https://github.com/SiyaKupiso)
- [LinkedIn](https://www.linkedin.com/in/siyabonga-kupiso)
