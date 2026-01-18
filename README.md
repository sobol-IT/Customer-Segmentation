# Customer Segmentation & Campaign Strategy

## Executive Summary

This project analyzed 49,661 e-commerce customers using RFM (Recency, Frequency, Monetary) analysis and K-means clustering to identify five distinct customer segments. The analysis revealed that the top two segments—Champions and At Risk—drive 58.7% of total revenue ($400.0M out of $681.3M), highlighting critical opportunities for targeted marketing campaigns to retain high-value customers and prevent churn.

## Project Overview

This project uses RFM (Recency, Frequency, Monetary) analysis combined with K-means clustering to segment 49,661 customers from an e-commerce dataset. The goal was to identify which customer segments drive the most revenue and develop targeted marketing strategies for each group.

## Dataset

- **Source**: [E-commerce Customer for Behavior Analysis](https://www.kaggle.com/datasets/shriyashjagtap/e-commerce-customer-for-behavior-analysis?resource=download&select=ecommerce_customer_data_large.csv) (Kaggle)
- **Type**: Synthetic dataset
- **Time Period**: January 2020 - September 2023
- **Volume**: 250,000 transactions from 49,661 unique customers
- **Average Transactions per Customer**: 5.03 (range: 1-17 transactions)
- **Data Quality**: Handled 47,382 missing values in Returns column (filled with 0)

## Methodology

### Data Processing
1. **Data Cleaning**: Handled missing values in returns data (47,382 nulls filled with 0), converted date formats, and validated data integrity
2. **RFM Calculation**: 
   - **Recency**: Days since last purchase (inverse scoring - recent purchases score higher)
   - **Frequency**: Total number of transactions per customer
   - **Monetary**: Total purchase amount per customer
   - Each metric scored on a 1-5 scale using quantile-based binning

### Clustering Approach
- Applied K-means clustering to RFM scores to identify natural customer groups
- Used the elbow method to determine optimal number of clusters (k=5)
- Implemented data-driven segment labeling based on actual cluster characteristics

### Analysis
- Analyzed revenue distribution across segments
- Identified high-value customer groups
- Developed actionable marketing strategies for each segment

## Key Findings

- **Total Revenue**: $681.3M across all customer segments
- **Total Customers**: 49,661
- **Top 2 Segments**: Champions and At Risk segments together account for **58.7% of total revenue** ($400.0M out of $681.3M)
- **Champions Segment**: Accounts for **33.5% of revenue** ($228.4M) with 11,301 customers
- **At Risk Segment**: Represents **25.2% of revenue** ($171.6M) with 8,563 customers

## Segment Breakdown

| Segment | Customer Count | Total Revenue | Revenue % |
|---------|---------------|---------------|-----------|
| Champions | 11,301 | $228.4M | 33.5% |
| At Risk | 8,563 | $171.6M | 25.2% |
| About to Sleep | 7,855 | $103.1M | 15.1% |
| Potential Loyalists | 9,567 | $93.9M | 13.8% |
| Lost | 12,375 | $84.3M | 12.4% |

## Segmentation Dashboard

![Customer Segmentation Dashboard](outputs/segmentation_dashboard.png)

The dashboard visualizes:
- Total revenue by segment (horizontal bar chart)
- Customer count distribution (vertical bar chart)
- RFM score heatmap showing behavioral patterns
- Revenue vs. customer count scatter plot for segment prioritization

## Campaign Recommendations

Based on the analysis, here are the recommended strategies for each segment:

### Champions (Priority: HIGH)
- **Strategy**: VIP program and exclusive offers
- **Actions**: Loyalty rewards, early access to new products, referral bonuses
- **Goal**: Keep these customers engaged and increase their lifetime value
- **Revenue Impact**: 33.5% of total revenue (11,301 customers)

### At Risk (Priority: CRITICAL)
- **Strategy**: Win-back campaigns
- **Actions**: Special discounts, personalized outreach, feedback surveys
- **Goal**: Re-engage these high-value customers before they fully churn
- **Revenue Impact**: 25.2% of total revenue (8,563 customers)

### About to Sleep (Priority: MEDIUM)
- **Strategy**: Reactivation campaigns
- **Actions**: Limited-time offers, product recommendations, engagement emails
- **Goal**: Prevent them from moving into the Lost segment
- **Revenue Impact**: 15.1% of total revenue (7,855 customers)

### Potential Loyalists (Priority: HIGH)
- **Strategy**: Upsell and cross-sell campaigns
- **Actions**: Product bundles, upgrade incentives, loyalty points
- **Goal**: Increase their average order value and purchase frequency
- **Revenue Impact**: 13.8% of total revenue (9,567 customers)

### Lost (Priority: LOW)
- **Strategy**: Re-acquisition with cost-effective methods
- **Actions**: Test low-cost campaigns, new product launches
- **Goal**: Re-engage only if it's cost-effective
- **Revenue Impact**: 12.4% of total revenue (12,375 customers)

## Project Structure

```
Segmentation/
├── data/
│   ├── raw/                    # Original dataset
│   └── processed/               # Cleaned data and final results
├── notebooks/
│   ├── 01_exploration.ipynb     # Data exploration and cleaning
│   ├── 02_rfm_clustering.ipynb  # RFM calculation and clustering
│   └── 03_analysis_campaigns.ipynb  # Analysis and visualizations
├── src/
│   ├── rfm.py                   # RFM calculation functions
│   └── clustering.py            # K-means clustering functions
└── outputs/                     # Generated visualizations
```


## Technologies Used

- **Python**: Core programming language
- **pandas**: Data manipulation and analysis
- **scikit-learn**: K-means clustering algorithm
- **matplotlib & seaborn**: Data visualization
- **Jupyter**: Interactive analysis and documentation

## Setup

1. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the notebooks in order to reproduce the analysis:
   - `01_exploration.ipynb`: Data exploration and cleaning
   - `02_rfm_clustering.ipynb`: RFM calculation and clustering
   - `03_analysis_campaigns.ipynb`: Analysis and visualizations

## Limitations & Future Work

### Limitations
- This analysis uses a **synthetic dataset**, so results may not reflect real-world customer behavior patterns
- The dataset may not capture the full complexity of actual e-commerce customer interactions
- Limited feature set - only transaction-level data was used (no product categories, customer demographics, or behavioral signals)
- Clustering approach assumes static customer segments; real customers may transition between segments more dynamically

### Future Enhancements
- Incorporate additional features (product categories, purchase channels, customer demographics)
- Implement dynamic segmentation that updates as new data arrives
- A/B testing framework to validate campaign recommendations
- Predictive modeling to forecast customer lifetime value
- Integration with marketing automation platforms for campaign execution