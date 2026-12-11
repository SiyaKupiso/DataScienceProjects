# House Sales in King County, USA — Data Analysis and Regression

A Python data-analysis and regression project exploring house-sale prices in King County, Washington, using the historical dataset supplied through IBM Skills Network coursework.

> **Coursework attribution:** This project is based on the IBM Skills Network / Coursera *Data Analysis with Python* final project, “House Sales in King County, USA”. The original dataset contains house sales from May 2014 to May 2015 and is based on the King County house-sales dataset published on Kaggle. The submitted notebook was a guided course assignment. This repository reorganises its analysis into a documented, reproducible Python script; it does not claim the original assignment or dataset as independent work.

## Business question

How well can residential sale prices be estimated from property characteristics such as living area, number of bedrooms and bathrooms, floors, waterfront status, view, grade and location?

## Dataset

The IBM Skills Network course-hosted CSV contains **21,613 records** and property attributes including:

- Sale price and date
- Bedrooms, bathrooms and floors
- Living area, lot area and basement area
- Waterfront and view indicators
- Condition and grade
- Year built and renovation year
- ZIP code and geographic coordinates
- Average living and lot area of nearby properties

The source notebook describes the sales period as May 2014 to May 2015. The course CSV is a modified teaching extract of the King County dataset.

## Workflow

1. **Load and inspect** the CSV with Pandas; review column types and descriptive statistics.
2. **Clean the data** by removing the identifier/index columns and replacing missing bedroom and bathroom values with their respective column means.
3. **Explore the data** using floor-count frequencies, a waterfront/price boxplot, a living-area regression plot and Pearson correlations.
4. **Develop regression models** using living area alone, a selected multi-feature set and a standardisation/polynomial/linear-regression pipeline.
5. **Evaluate and refine** Ridge regression models using a 15% test split and a second-degree polynomial transformation.

## Main features used in the multi-feature models

- floors
- waterfront
- lat
- bedrooms
- sqft_basement
- view
- bathrooms
- sqft_living15
- sqft_above
- grade
- sqft_living

## Results recorded in the submitted course notebook

The values below are transcribed from the executed notebook outputs. The first four R-squared values were calculated on the same full dataset used to fit each model; they are **training/in-sample scores**, not held-out test performance. Only the final two Ridge regression results were evaluated on the held-out test set.

| Model / analysis | Recorded result |
|---|---:|
| Linear regression using longitude only | R² = 0.00047 |
| Linear regression using sqft_living only | R² = 0.49285 |
| Linear regression using the 11 listed features | R² = 0.65770 |
| StandardScaler + degree-2 PolynomialFeatures + LinearRegression pipeline | R² = 0.75134 |
| Ridge regression, alpha = 0.1, test set | R² = 0.64788 |
| Degree-2 polynomial features + Ridge, alpha = 0.1, test set | R² = 0.70027 |

The original notebook used a 15% test set and `random_state=1`, resulting in 18,371 training records and 3,242 test records.

### Exploratory findings from the notebook

- The dataset contained 13 missing bedroom values and 10 missing bathroom values.
- After mean imputation, both columns had zero missing values.
- `sqft_living` had the strongest positive correlation with price among the listed numeric features (0.7020).
- `grade` was the next strongest positive correlation (0.6674), followed by `sqft_above` (0.6056).
- The `sqft_above` regression plot showed a positive relationship with price.
- The notebook counted 10,680 one-floor homes and 8,241 two-floor homes.

Correlation describes association, not causation. The notebook's waterfront boxplot compares the price distributions for waterfront and non-waterfront properties; it does not establish that waterfront status alone causes a higher sale price.

## Important modelling limitations

- **Imputation before splitting:** the submitted notebook fills missing values before the train/test split. This allows information from the eventual test set to influence preprocessing. For a production-quality evaluation, imputation should be fitted on training data only, ideally inside a scikit-learn Pipeline.
- **In-sample versus test scores:** the first three model scores are in-sample. They should not be compared directly with the two held-out test scores as if they measured the same thing.
- **Feature engineering and validation:** the notebook does not report cross-validation results, residual diagnostics or a systematic search over Ridge regularisation strengths.
- **Historical scope:** these records represent a historical period and should not be used as current house-price estimates.
- **Prediction is not valuation advice:** model outputs from this coursework exercise are not professional property valuations.

The script in this repository is designed to reproduce the notebook's main workflow and reported metrics. Minor numerical differences may occur with different library versions.

## Run the analysis

Requirements: Python 3.9 or later and an internet connection to download the course dataset.

1. Clone the repository and open this project folder.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the analysis:

   ```bash
   python analysis.py
   ```

The script downloads the CSV from the IBM Skills Network course data host. It prints the analysis and model scores and saves exploratory charts in the `outputs/` directory. The dataset and generated charts are not committed to the repository.

## Data source and attribution

- [IBM Skills Network course dataset — kc_house_data_NaN.csv](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/data/kc_house_data_NaN.csv)
- [Original King County house-sales dataset on Kaggle](https://www.kaggle.com/datasets/harlfoxem/housesalesprediction)

The course-hosted CSV is the version used by the submitted notebook.

## Author

**Siyabonga Kupiso**  
[GitHub](https://github.com/SiyaKupiso) · [LinkedIn](https://www.linkedin.com/in/siyabonga-kupiso)
