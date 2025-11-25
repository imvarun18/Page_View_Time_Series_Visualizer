# Page View Time Series Visualizer

This project visualizes time series data using line charts, bar charts, and box plots to analyze forum page view patterns.

## Project Structure

- `time_series_visualizer.py` - Main module containing visualization functions
- `main.py` - Test script to run all visualization functions
- `test_module.py` - Unit tests for the visualization functions
- `fcc-forum-pageviews.csv` - Data file containing daily page views from 2016-05-09 to 2019-12-03

## Data

The dataset contains daily page views for the freeCodeCamp forum from May 9, 2016, to December 3, 2019. The data is cleaned by removing the top 2.5% and bottom 2.5% of outliers.

## Functions

### draw_line_plot()
Creates a line chart showing daily page views over time with:
- Title: "Daily freeCodeCamp Forum Page Views 5/2016-12/2019"
- X-axis label: "Date"
- Y-axis label: "Page Views"

### draw_bar_plot()
Creates a bar chart showing average daily page views for each month grouped by year with:
- X-axis label: "Years"
- Y-axis label: "Average Page Views"
- Legend title: "Months"
- Month labels from January to December

### draw_box_plot()
Creates two adjacent box plots showing:
1. Year-wise Box Plot (Trend) - showing data distribution across years
2. Month-wise Box Plot (Seasonality) - showing data distribution across months

## Requirements

- pandas
- matplotlib
- seaborn

## Usage

To generate all visualizations:

```bash
python main.py
```

This will create three PNG files: `line_plot.png`, `bar_plot.png`, and `box_plot.png`.

To run tests:

```bash
python -m unittest test_module
```
