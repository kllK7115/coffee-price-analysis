# Coffee Price Analysis

**Project by Khalid**

How much of a difference in coffee package prices comes from package size? This exploratory analysis compares prices and weights across honey, natural, and washed coffees and adds a price-per-100-g comparison.

![Four charts covering coffee prices, package weights, and price distributions by processing method](results/coffee_analysis.png)

## What the analysis does

- Summarizes price, weight, and price per 100 g with medians, quartiles, means, standard deviations, and sample variances.
- Measures the Pearson association between package weight and price and plots the relationship.
- Compares the distributions of package price and unit price by processing method. The line inside each box marks the median and the box spans the middle 50% of values.

## Results from the generated sample

| Process | Median package weight | Median package price | Median price per 100 g |
| --- | ---: | ---: | ---: |
| Honey | 500 g | 21.28 | 4.07 |
| Natural | 375 g | 14.60 | 4.03 |
| Washed | 250 g | 10.93 | 4.03 |

Weight and package price had a Pearson correlation of **0.990**. The largest gap between group medians was about **10.35 currency units per package** and about **0.04 per 100 g**.

## Data and interpretation

The original course presentation outlined the analysis and contained placeholders for summary statistics. Its underlying dataset was unavailable. The [included sample](data/synthetic_coffee.csv) contains 96 generated products, with 32 per method. The sample deliberately gives the methods different mixes of package sizes while drawing unit prices from the same range. Use one currency across all rows.

The example illustrates a composition effect: processing groups can show different package prices when package sizes differ. A unit-price comparison helps account for size. Neither correlation nor group differences alone establish causation. These results describe the generated sample.

## Run the analysis

Use Python 3.12 and a CSV with `price,weight_g,process` columns. Both numeric fields must be finite and positive.

```bash
python -m pip install -r requirements.txt
python analyze.py data/synthetic_coffee.csv
```

The script generates the four-panel figure, [descriptive statistics](results/descriptive_statistics.csv), [processing summary](results/by_process.csv), and [correlation](results/summary.json).

[Matplotlib reference on reading box plots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.boxplot.html)
