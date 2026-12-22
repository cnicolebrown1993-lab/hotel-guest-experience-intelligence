# Hotel Guest Experience Intelligence

[![Pipeline validation](https://github.com/cnicolebrown1993-lab/hotel-guest-experience-intelligence/actions/workflows/pipeline-validation.yml/badge.svg)](https://github.com/cnicolebrown1993-lab/hotel-guest-experience-intelligence/actions/workflows/pipeline-validation.yml)

## Overview

An end-to-end hospitality analytics project that transforms historical hotel guest reviews into actionable intelligence for hotel leadership and guest experience teams.

The project integrates Python-based data preparation, rule-based feedback classification, data quality validation, and interactive Tableau dashboards.

## Key Business Findings

- **Overall satisfaction masks risk:** 8.40/10 average rating, yet 86,717 of 515,212 reviews (16.83%) scored below 7.
- **Market and property exceptions:** the UK had the highest observed low-rating share (18.3%); the ten highest-ranked eligible properties were at or above 50.0% with a 100-review minimum.
- **Service prioritization:** food/beverage was the most prevalent negative theme (17.3%), while reviews mentioning cleanliness and staff/service in negative text were low-rated 51.1% and 46.1% of the time, respectively.
- **Guest segments:** business reviews had a 24.3% low-rating share versus 15.2% for leisure, a 9.1-percentage-point gap. Solo travelers also showed elevated dissatisfaction (21.3%).

The recommended approach is to prioritize staff service recovery and room-quality controls, investigate property exceptions, and test targeted business-guest improvements. These are historical associations, not current hotel performance or causal estimates.

[Read the full business findings, recommendations, and 30/60/90-day operational action plan](docs/business-findings.md)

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
| Low-rating share (score below 7/10) | 16.83% |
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
- GitHub Actions (continuous integration)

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

The pipeline generates `hotel_reviews_cleaned.csv`, `theme_analysis_summary.csv`, and `classification_quality_review_v2.csv` in `data/processed/`.

## Automated Testing

GitHub Actions runs the Python pipeline on a small, synthetic dataset using Python 3.13 and the pinned dependencies in `requirements.txt`. The test verifies exact duplicate removal, property identification, the rating threshold, review placeholder handling, representative theme classification, guest segmentation, missing coordinates, and exported results.

Run the same test locally after installing the dependencies:

```bash
python -m unittest discover -s tests -v
```

The synthetic test does not require the Kaggle dataset and is not a full audit of the historical data or the accuracy of the keyword classifier.

## Data Source

[515K Hotel Reviews Data in Europe — Kaggle](https://www.kaggle.com/datasets/jiashenliu/515k-hotel-reviews-data-in-europe)

## Author

Cassandra Brown

Data Analyst | Business Intelligence | Customer Experience Analytics

## Project Status

Portfolio case study complete: interactive dashboard published, reproducible Python data preparation, documented business recommendations, and automated validation via GitHub Actions.
