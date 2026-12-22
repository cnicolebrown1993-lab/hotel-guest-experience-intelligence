# Hotel Guest Experience Intelligence

## Overview

An end-to-end hospitality analytics project that transforms historical hotel guest reviews into actionable intelligence for hotel leadership and guest experience teams.

The project integrates Python-based data preparation, rule-based feedback classification, data quality validation, and interactive Tableau dashboards.

## Executive Dashboard

[View the Interactive Tableau Dashboard](https://public.tableau.com/app/profile/cassandra.brown5979/viz/Hotel_Guest_Experience_Intelligence/ExecutiveOverview)

![Executive Overview](tableau/screenshots/Executive%20Overview.png)

![Service Experience](tableau/screenshots/Service%20Experience.png)

![Guest Intelligence](tableau/screenshots/Guest%20Intelligence.png)

## Dataset at a Glance

| Metric | Value |
|---|---:|
| Original reviews | 515,738 |
| Cleaned reviews | 515,212 |
| Exact duplicates removed | 526 |
| Unique hotel properties | 1,494 |
| Countries | 6 |
| Average guest rating | 8.40/10 |
| Low-rating share | 16.83% |
| Review period | August 2015 – August 2017 |

## Business Objectives

- Monitor guest satisfaction and identify emerging trends.
- Identify hotel properties requiring operational attention.
- Evaluate recurring positive and negative feedback themes.
- Prioritize service improvement opportunities.
- Support evidence-based decisions by hospitality leadership.

## Data Preparation

The Python pipeline performs:

- Exploratory data analysis and data quality auditing.
- Exact duplicate removal.
- Date and geographic data validation.
- Hotel identification and guest segmentation.
- Review text cleaning.
- Keyword-based service theme classification.
- Rating and dissatisfaction analysis.
- Dataset export and post-export validation.

## Dashboard Experience

### Executive Overview
High-level guest satisfaction metrics, historical trends, and property performance comparisons.

### Service Experience
Analysis of recurring complaints, service themes, and their relationship with guest ratings.

### Guest Intelligence
Guest segmentation and experience patterns across different traveler groups.

## Analytical Limitations

The dataset represents historical reviews and should not be interpreted as current hotel performance.

Service themes are identified using keyword-based classification rather than a trained natural language processing model. A review can contain multiple themes, and theme associations do not establish causation.

## Technology Stack

- Python 3.13
- pandas
- Tableau Desktop and Tableau Public
- Git and GitHub

## Reproduce the Analysis

1. Clone this repository.
2. Download the original dataset from Kaggle.
3. Place `Hotel_Reviews.csv` in `data/raw/`.
4. Create and activate a Python virtual environment.
5. Install the required dependencies.
6. Execute the data preparation script.

```bash
python -m pip install -r requirements.txt
python src/clean_hotel_reviews.py
```

The cleaned dataset will be generated in `data/processed/`.

## Data Source

[515K Hotel Reviews Data in Europe — Kaggle](https://www.kaggle.com/datasets/jiashenliu/515k-hotel-reviews-data-in-europe)

## Author

Cassandra Brown

Data Analyst | Business Intelligence | Customer Experience Analytics

## Project Status

Interactive dashboard published. Python data preparation pipeline completed.
