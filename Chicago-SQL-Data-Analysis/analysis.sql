-- Chicago Socioeconomic, School and Crime Data Analysis
-- Based on the IBM Skills Network / Coursera final-module assignment.
-- Run after creating the database with: python load_data.py

-- 1. Count the crime records in the prepared course dataset.
SELECT COUNT(*) AS number_of_crimes
FROM CHICAGO_CRIME_DATA;

-- 2. Community areas with per-capita income below $11,000.
SELECT
    COMMUNITY_AREA_NUMBER,
    COMMUNITY_AREA_NAME,
    PER_CAPITA_INCOME
FROM CENSUS_DATA
WHERE PER_CAPITA_INCOME < 11000
ORDER BY PER_CAPITA_INCOME ASC;

-- 3. Case numbers whose crime descriptions mention a minor.
-- This is a text match on the prepared DESCRIPTION field.
SELECT
    CASE_NUMBER,
    PRIMARY_TYPE,
    DESCRIPTION,
    LOCATION_DESCRIPTION
FROM CHICAGO_CRIME_DATA
WHERE DESCRIPTION LIKE '%MINOR%';

-- 4. Kidnapping records whose description identifies a child-related incident.
SELECT
    CASE_NUMBER,
    PRIMARY_TYPE,
    DESCRIPTION,
    LOCATION_DESCRIPTION
FROM CHICAGO_CRIME_DATA
WHERE PRIMARY_TYPE = 'KIDNAPPING'
  AND DESCRIPTION LIKE '%CHILD%';

-- 5. Distinct crime types recorded at school locations.
SELECT DISTINCT
    PRIMARY_TYPE
FROM CHICAGO_CRIME_DATA
WHERE LOCATION_DESCRIPTION LIKE '%SCHOOL%'
ORDER BY PRIMARY_TYPE;

-- 6. Average safety score by school type.
SELECT
    "Elementary, Middle, or High School" AS school_type,
    ROUND(AVG(SAFETY_SCORE), 2) AS average_safety_score
FROM CHICAGO_PUBLIC_SCHOOLS
GROUP BY "Elementary, Middle, or High School"
ORDER BY school_type;

-- 7. Five community areas with the highest percentage of households below poverty.
SELECT
    COMMUNITY_AREA_NAME,
    PERCENT_HOUSEHOLDS_BELOW_POVERTY
FROM CENSUS_DATA
ORDER BY PERCENT_HOUSEHOLDS_BELOW_POVERTY DESC
LIMIT 5;

-- 8. Community-area number with the highest crime-record count.
SELECT
    COMMUNITY_AREA_NUMBER,
    COUNT(*) AS number_of_incidents
FROM CHICAGO_CRIME_DATA
WHERE COMMUNITY_AREA_NUMBER IS NOT NULL
GROUP BY COMMUNITY_AREA_NUMBER
ORDER BY number_of_incidents DESC, COMMUNITY_AREA_NUMBER
LIMIT 1;

-- 9. Community-area name with the highest hardship index.
SELECT
    COMMUNITY_AREA_NAME
FROM CENSUS_DATA
WHERE HARDSHIP_INDEX = (
    SELECT MAX(HARDSHIP_INDEX)
    FROM CENSUS_DATA
);

-- 10. Community-area name corresponding to the highest crime-record count.
SELECT
    COMMUNITY_AREA_NAME,
    COMMUNITY_AREA_NUMBER
FROM CENSUS_DATA
WHERE COMMUNITY_AREA_NUMBER = (
    SELECT COMMUNITY_AREA_NUMBER
    FROM CHICAGO_CRIME_DATA
    WHERE COMMUNITY_AREA_NUMBER IS NOT NULL
    GROUP BY COMMUNITY_AREA_NUMBER
    ORDER BY COUNT(*) DESC, COMMUNITY_AREA_NUMBER
    LIMIT 1
);
