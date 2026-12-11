"""Reproduce the IBM Skills Network King County house-sales analysis.

Run:
    pip install -r requirements.txt
    python analysis.py

The script downloads the course CSV and writes charts to ./outputs/.
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.model_selection import train_test_split

DATA_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/"
    "FinalModule_Coursera/data/kc_house_data_NaN.csv"
)
OUTPUT_DIR = Path(__file__).with_name("outputs")
FEATURES = [
    "floors", "waterfront", "lat", "bedrooms", "sqft_basement",
    "view", "bathrooms", "sqft_living15", "sqft_above", "grade",
    "sqft_living",
]


def load_and_clean_data() -> pd.DataFrame:
    """Load the course data and apply the cleaning steps from the notebook."""
    frame = pd.read_csv(DATA_URL)
    frame = frame.drop(columns=["id", "Unnamed: 0"], errors="ignore")

    # Reproduce the submitted notebook's mean-imputation approach.
    for column in ["bedrooms", "bathrooms"]:
        frame[column] = frame[column].fillna(frame[column].mean())

    return frame


def create_exploratory_charts(frame: pd.DataFrame) -> None:
    """Save the two main exploratory plots requested in the course notebook."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    plt.figure(figsize=(8, 5))
    sns.boxplot(data=frame, x="waterfront", y="price")
    plt.title("House Sale Prices by Waterfront Status")
    plt.xlabel("Waterfront (0 = No, 1 = Yes)")
    plt.ylabel("Sale price")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "waterfront_price_boxplot.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.regplot(data=frame, x="sqft_above", y="price",
                scatter_kws={"alpha": 0.25, "s": 12},
                line_kws={"color": "red"})
    plt.ylim(0, None)
    plt.title("Sale Price vs. Above-Ground Living Area")
    plt.xlabel("Above-ground living area (sq ft)")
    plt.ylabel("Sale price")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "sqft_above_price_regression.png", dpi=160)
    plt.close()

    numeric = frame.select_dtypes(include=[np.number])
    correlations = numeric.corr()["price"].drop("price").sort_values()
    plt.figure(figsize=(8, 7))
    correlations.plot(kind="barh")
    plt.title("Correlation of Numeric Features with Sale Price")
    plt.xlabel("Pearson correlation")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "feature_price_correlations.png", dpi=160)
    plt.close()


def main() -> None:
    frame = load_and_clean_data()

    print(f"Rows: {len(frame):,}")
    print(f"Columns after dropping identifiers: {len(frame.columns)}")
    print("\nMissing values after mean imputation:")
    print(frame[["bedrooms", "bathrooms"]].isna().sum())
    print("\nFloor counts:")
    print(frame["floors"].value_counts().sort_index().to_string())

    numeric = frame.select_dtypes(include=[np.number])
    correlations = numeric.corr()["price"].sort_values()
    print("\nNumeric feature correlations with price:")
    print(correlations.to_string())

    create_exploratory_charts(frame)

    y = frame["price"]

    # Models 1-3 reproduce the full-data fitting approach in the assignment.
    model_longitude = LinearRegression().fit(frame[["long"]], y)
    print(f"\nLongitude-only in-sample R²: {model_longitude.score(frame[['long']], y):.8f}")

    model_living = LinearRegression().fit(frame[["sqft_living"]], y)
    print(f"Living-area-only in-sample R²: {model_living.score(frame[['sqft_living']], y):.8f}")

    x_features = frame[FEATURES]
    model_features = LinearRegression().fit(x_features, y)
    print(f"11-feature in-sample R²: {model_features.score(x_features, y):.8f}")

    pipeline = Pipeline([
        ("scale", StandardScaler()),
        ("polynomial", PolynomialFeatures(include_bias=False)),
        ("model", LinearRegression()),
    ])
    pipeline.fit(x_features, y)
    print(f"Scaled polynomial pipeline in-sample R²: {pipeline.score(x_features, y):.8f}")

    # Reproduce the notebook's 85/15 split and Ridge evaluations.
    x_train, x_test, y_train, y_test = train_test_split(
        x_features, y, test_size=0.15, random_state=1
    )
    print(f"\nTraining rows: {len(x_train):,}")
    print(f"Test rows: {len(x_test):,}")

    ridge = Ridge(alpha=0.1)
    ridge.fit(x_train, y_train)
    print(f"Ridge (alpha=0.1) test R²: {ridge.score(x_test, y_test):.8f}")

    polynomial = PolynomialFeatures(degree=2)
    x_train_poly = polynomial.fit_transform(x_train)
    x_test_poly = polynomial.transform(x_test)

    ridge_poly = Ridge(alpha=0.1)
    ridge_poly.fit(x_train_poly, y_train)
    print(
        "Degree-2 polynomial + Ridge (alpha=0.1) test R²: "
        f"{ridge_poly.score(x_test_poly, y_test):.8f}"
    )

    print(f"\nCharts saved in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
