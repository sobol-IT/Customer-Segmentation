import pandas as pd
import numpy as np

def calculate_rfm(df,
                  date_column='Purchase Date',
                  customer_id='Customer ID',
                  amount_column='Total Purchase Amount',
                  n_quantiles=5):
  """
  Calculate RFM for all customers

  Args:
    df: DataFrame of customer purchases
    date_column: Name of date column
    customer_id: Name of customer id column
    amount_column: Name of total purchase column
    n_quantiles: Number of score groups (default = 5)

  Returns:
    DataFrame with Customer ID and R, F, M scores
  """
  # Calculate values
  today = df[date_column].max()
  recency = (today - df.groupby(customer_id)[date_column].max()).dt.days
  frequency = df.groupby(customer_id).size()
  monetary = df.groupby(customer_id)[amount_column].sum()

  # Combine into DataFrame
  rfm_df = pd.DataFrame({
    'Recency': recency,
    'Frequency': frequency,
    'Monetary': monetary
  })

  # Make Customer ID a column
  rfm_df = rfm_df.reset_index()

  # Calculate scores
  rfm_df['R_score'] = pd.qcut(rfm_df['Recency'], q=n_quantiles, labels=False, duplicates='drop') + 1
  rfm_df['F_score'] = pd.qcut(rfm_df['Frequency'], q=n_quantiles, labels=False, duplicates='drop') + 1
  rfm_df['M_score'] = pd.qcut(rfm_df['Monetary'], q=n_quantiles, labels=False, duplicates='drop') + 1

  # Reverse R score
  rfm_df['R_score'] = (n_quantiles + 1) - rfm_df['R_score']

  return rfm_df