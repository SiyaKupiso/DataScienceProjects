# Automobile Sales Analytics Dashboard

An interactive Python dashboard for exploring historical automobile sales patterns across yearly and recession-period views.

## Project overview

This project uses a historical automobile-sales dataset to explore how sales, vehicle categories, advertising expenditure and unemployment rates vary across time and economic conditions.

The dashboard provides two report modes:

- **Yearly Statistics** — a year selector and four charts covering the overall annual trend, monthly sales, average sales by vehicle type and advertising expenditure by vehicle type.
- **Recession Period Statistics** — four charts covering average sales over recession years, vehicle-type sales, advertising expenditure share and sales across unemployment rates.

## Skills demonstrated

- Loading and validating a CSV dataset with Pandas
- Filtering records and aggregating measures with groupby
- Building interactive dashboards with Plotly Dash
- Creating line, bar and pie charts with Plotly Express
- Using Dash callbacks to connect dropdown inputs to dashboard outputs
- Building a responsive layout and deriving available years from the dataset

## Technology

- Python
- Pandas
- Plotly
- Dash

## Run the application

1. Clone this repository and open this project folder.
2. Create and activate a Python virtual environment (recommended).
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   python app.py
   ```

5. Open the local address printed in the terminal (usually http://127.0.0.1:8050/).

The application downloads the dataset from the source URL when it starts, so an internet connection is required.

## Dataset

The project uses the automobile sales CSV hosted by IBM Skills Network:

[Dataset source](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv)

The dashboard is based on a learning assignment from the IBM Skills Network data-visualisation coursework. The application has been reorganised and documented as a standalone portfolio project. The dataset remains attributed to its original course source.

## Analytical considerations

- The charts describe patterns in the supplied historical dataset; they do not establish that recession conditions or unemployment caused a change in sales.
- The dataset is historical course material, not a live automobile-market feed.
- The dashboard calculates the available year range directly from the loaded dataset rather than assuming fixed start and end years.

## Future improvements

- Add automated tests for data validation and aggregation functions.
- Add KPI cards for total sales, average sales and advertising expenditure.
- Add filters for vehicle type and economic period.
- Deploy the dashboard to a hosting platform.

## Author

**Siyabonga Kupiso**  
[GitHub](https://github.com/SiyaKupiso) · [LinkedIn](https://www.linkedin.com/in/siyabonga-kupiso)
