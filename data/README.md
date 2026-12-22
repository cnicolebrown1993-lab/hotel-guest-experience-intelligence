# Data Documentation

## Source

[515K Hotel Reviews Data in Europe](https://www.kaggle.com/datasets/jiashenliu/515k-hotel-reviews-data-in-europe)

Published by Jiashen Liu on Kaggle.

## Raw Data

Place the original dataset in:

`data/raw/Hotel_Reviews.csv`

The original dataset contains 515,738 review records and 17 fields.

## Processed Data

Run:

```bash
python src/clean_hotel_reviews.py
```

The pipeline generates:

`data/processed/hotel_reviews_cleaned.csv`

## Data Quality

- 526 exact duplicate records removed.
- 515,212 records retained.
- Hotel properties identified using hotel name and address.
- Review dates validated.
- Missing coordinates identified.
- Guest feedback placeholders handled.
- Final exported dataset validated against in-memory results.

## Data Storage

Raw and processed CSV files are intentionally excluded from Git version control because of their size.

Download the source dataset and execute the Python pipeline to reproduce the analysis.