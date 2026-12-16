# Airbnb Cape Town: data cleaning, wrangling and EDA

This project cleans and explores 27,760 Cape Town Airbnb listings from [Inside Airbnb](https://insideairbnb.com) (snapshot of 23 Sep 2026). It merges two raw files, cleans and reshapes the data, builds new features from text fields, then explores prices, availability and ratings by room type.

![Price by room type](results/price_by_room_type_log.png)

## Pipeline

1. **Merge** the detailed listings (90 columns) with the summary listings (19 columns) on `id`, giving 108 columns.
2. **Clean:**
   - Drop columns that are more than 50% empty, plus URL and scrape metadata.
   - Keep 21 analysis columns.
   - Drop rows with missing values, which leaves **19,755 listings**, and check for duplicates.
   - Parse `price` from text such as `"$1,234.00"`.
   - Convert categories and dates to the right types, and lowercase and trim text.
3. **Build features:**
   - Flags for the amenities wifi, air conditioning, kitchen and parking.
   - Flags for the description keywords family-friendly, luxury and budget.
   - Flags for host verification by email, phone or government ID.
4. **Explore:**
   - Summary statistics and distributions.
   - Boxplots, scatter plots, a correlation heatmap and a pairplot.
   - Review activity by month.
   - ANOVA of price, availability and rating by room type.

## Findings

| Room type | Listings | Median price / night (ZAR) | Median availability (days/yr) | Median rating |
|---|---|---|---|---|
| Entire home/apt | 17,330 | 2,050 | 252 | 4.89 |
| Hotel room | 63 | 1,608 | 307 | 4.83 |
| Private room | 2,328 | 950 | 270 | 4.89 |
| Shared room | 34 | 473 | 324 | 4.67 |

- **Entire homes dominate the market.** They make up 88% of cleaned listings and cost about twice as much as a private room.
- **Room type is linked to price, availability and rating.** The one-way ANOVA is significant for all three (p < 10⁻²⁰). Shared rooms have the lowest prices and ratings and are the most often available.
- **Prices are heavily skewed.** The 99th percentile for entire homes is R23,278 but the maximum is R975,000, which is most likely an entry error. That's why the price chart uses a log scale. Because the ANOVA uses raw prices, these outliers affect it.

## Run it

```bash
pip install -r requirements.txt
python data/download.py          # downloads the snapshot into data/raw/ (about 21 MB, not committed)
jupyter notebook notebooks/airbnb_cape_town_eda.ipynb
```

## Data and licence

The data comes from Inside Airbnb, Cape Town, 23 September 2026, and is published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The raw files aren't stored in this repo; `data/download.py` fetches them.
