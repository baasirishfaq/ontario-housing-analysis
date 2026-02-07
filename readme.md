# Ontario Housing Supply Progress Analysis (2024)

## Overview
This project explores Ontario’s housing supply progress using publicly available government data. The goal was to perform exploratory data analysis (EDA) to understand how municipalities are performing relative to their housing targets and to communicate insights through visualizations.

The analysis focuses on comparing municipal housing targets, actual progress, and overall performance status using Python-based data analysis tools.

## Dataset
Source: Ontario Open Data Portal  
Ministry: Municipal Affairs and Housing  

Dataset:
Ontario’s Housing Supply: January–December 2024

The dataset includes information for 50+ Ontario municipalities:
- 10-year housing targets (2022–2031)
- Total housing progress since 2022
- Annual target for 2024
- Total housing progress achieved in 2024
- Progress as a percentage of target
- Housing target status (Not met / On track / Exceeded)

This data helps evaluate how municipalities are progressing toward provincial housing goals.

## Tools & Technologies
- Python
- Pandas (data cleaning and analysis)
- Matplotlib & Seaborn (visualization)

## Analysis Performed
- Loaded and cleaned CSV data using Pandas
- Converted percentage fields into numeric format
- Generated summary statistics
- Created visualizations to identify trends and comparisons:
  - Top municipalities by housing progress
  - Largest municipal housing targets
  - Relationship between targets and actual progress
  - Distribution of target achievement status

## Key Insights
- Toronto has the largest housing target in the province by a significant margin.
- Several smaller municipalities exceeded their 2024 housing targets by over 100%.
- Many large and fast-growing cities have not yet met their targets.
- Housing progress varies widely across municipalities, indicating uneven development performance across Ontario.

## Visualizations
This project generates and saves the following charts:

- `top10_progress.png`  
  Top 10 municipalities by percentage progress toward 2024 housing targets.

- `largest_targets.png`  
  Municipalities with the largest 10-year housing targets.

- `progress_vs_target.png`  
  Scatter plot showing the relationship between total housing targets and progress since 2022.

- `status_breakdown.png`  
  Pie chart showing distribution of municipalities by housing target status.
