
# Page View Time Series Visualizer

freeCodeCamp **Data Analysis with Python** certification project visualizing daily freeCodeCamp forum page views (May 2016 – December 2019).

## Overview

- Filters out top and bottom 2.5% page-view outliers before plotting.
- Generates:
  - `line_plot.png` — Daily page views time series
  - `bar_plot.png` — Average daily page views grouped by year and month
  - `box_plot.png` — Year-wise trend and month-wise seasonality box plots

## Project Structure

- `time_series_visualizer.py` — Data cleaning and visualization functions
- `fcc-forum-pageviews.csv` — Forum page views dataset
- `line_plot.png`, `bar_plot.png`, `box_plot.png` — Generated visualizations
- `main.py` — Entry point and test runner
- `test_module.py` — Unit tests

## Setup & Usage

```bash
python -m pip install pandas numpy matplotlib seaborn
python main.py
