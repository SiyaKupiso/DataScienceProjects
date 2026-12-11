# Chicago Socioeconomic, School and Crime Data Analysis

A SQL portfolio project using SQLite to explore three Chicago datasets: community-area socioeconomic indicators, public-school performance and recorded crime incidents.

> **Coursework attribution:** This project is based on the IBM Skills Network / Coursera *Databases and SQL for Data Science with Python* final-module assignment. The original assignment structure and dataset are credited to IBM Skills Network and the City of Chicago. The queries have been reorganised and documented for portfolio presentation; this is a refined course-based project, not wholly original research.

## Project questions

1. How many crime records are in the dataset?
2. Which community areas have per-capita income below $11,000?
3. Which case numbers have descriptions referring to minors?
4. Which kidnapping records describe a child-related incident?
5. Which distinct crime types were recorded at school locations?
6. What is the average safety score for each school type?
7. Which five community areas have the highest share of households below the poverty line?
8. Which community area has the most crime records?
9. Which community area has the highest hardship index?
10. Which community-area name corresponds to the highest crime-record count?

## Tools and SQL concepts

- SQLite
- Python and Pandas for loading source data into database tables
- SELECT, WHERE, LIKE, DISTINCT
- COUNT, AVG, GROUP BY, ORDER BY, LIMIT
- Scalar and nested subqueries
- Loading CSV data into relational tables

## Repository contents

| File | Purpose |
|---|---|
| analysis.sql | Ten documented SQL queries |
| load_data.py | Downloads the three course dataset CSVs and creates the SQLite tables |
| requirements.txt | Python dependencies |
| .gitignore | Excludes generated databases and local Python files |

## Setup and run

Requirements: Python 3.9 or later and an internet connection for the initial dataset download.

1. Clone the repository and change into this project directory.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Download the source datasets and create FinalDB.db:

   ```bash
   python load_data.py
   ```

4. Open the database in SQLite or a database client and run the statements in analysis.sql.

The loader replaces the three project tables each time it is run. The generated database is intentionally excluded from Git because it can be recreated from the source CSV files.

## Results recorded in the submitted course notebook

The figures below are transcribed from the executed outputs in the original notebook included in the supplied coursework archive.

| Question | Result recorded |
|---|---|
| Crime records | 533 |
| Community areas with per-capita income below $11,000 | West Garfield Park (Community Area 26), South Lawndale (Community Area 30), Fuller Park (Community Area 37), Riverdale (Community Area 54) |
| Records with descriptions mentioning minors | 2 case records |
| Child-related kidnapping record | Case HN144152 |
| Distinct crime types at school locations | Battery; Criminal Damage; Narcotics; Assault; Criminal Trespass; Public Peace Violation |
| Average safety score — elementary schools (ES) | 49.52 |
| Average safety score — high schools (HS) | 49.62 |
| Average safety score — middle schools (MS) | 48.00 |
| Five highest poverty percentages | Riverdale (56.5%), Fuller Park (51.2%), Englewood (46.6%), North Lawndale (43.1%), East Garfield Park (42.4%) |
| Community area with most crime records | Austin (Community Area 25) — 43 crime records |
| Highest hardship index | Riverdale |
| Community area name with most crime records | Austin (Community Area 25) |

The numbers in parentheses in the low-income results are **community-area identifiers**, not income values or rankings. The crime query's Area 25 is the identifier for **Austin**; the corresponding name lookup confirms that the community area with the highest recorded count in this prepared dataset is Austin, with 43 records. These are results from the specific historical, course-provided dataset, not current Chicago statistics.

## Interpretation and limitations

- The crime table contains 533 records in this prepared course dataset. It should not be interpreted as a complete or current count of crime in Chicago.
- The socioeconomic data and school report cards refer to historical reporting periods. Comparisons across the tables are descriptive and do not establish causation.
- The original question about minors is answered using a text match on the DESCRIPTION field. This identifies descriptions containing the word “MINOR”; it is not a comprehensive legal classification of every incident involving a person under 18.
- The child-related kidnapping query is narrowed to kidnapping records whose description contains “CHILD”.
- Area-level crime-record counts are based on rows with a non-NULL community-area number in the prepared crime table. The count is a count of records in this extract, not a rate adjusted for population, and it should not be used to compare current neighbourhood safety.

## Data sources

The original assignment loads these IBM Skills Network-hosted CSV extracts, sourced from City of Chicago data:

- [Chicago Census Data](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DB0201EN-SkillsNetwork/labs/FinalModule_Coursera_V5/data/ChicagoCensusData.csv)
- [Chicago Public Schools](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DB0201EN-SkillsNetwork/labs/FinalModule_Coursera_V5/data/ChicagoPublicSchools.csv)
- [Chicago Crime Data](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DB0201EN-SkillsNetwork/labs/FinalModule_Coursera_V5/data/ChicagoCrimeData.csv)

The supplied ZIP also contains census and school CSV extracts with different column headings. The loader intentionally uses the same prepared dataset URLs as the submitted assignment so that the SQL column names and recorded notebook results correspond.

## Author

**Siyabonga Kupiso**  
[GitHub](https://github.com/SiyaKupiso) · [LinkedIn](https://www.linkedin.com/in/siyabonga-kupiso)
