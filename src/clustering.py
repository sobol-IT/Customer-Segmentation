import pandas as pd
import numpy as np
from sklearn.cluster import KMeans

def find_optimal_k(rfm_df):
  """
  Find optimal values of k for K-means clustering

  Args:
    rfm_df: DataFrame with RFM scores of customers

  Returns:
    Dictionary with k values and WCSS
  """
  # Get RFM scores for clustering
  X = rfm_df[['R_score', 'F_score', 'M_score']].values

  wcss = [] # Stores scores of "effectiveness" of clustering

  for k in range(2, 11):
    kmeans = KMeans(n_clusters=k)
    kmeans.fit(X) # Trains KMeans() model

    # Store results
    wcss.append(kmeans.inertia_) # Extracts WCSS values

  return {'k_values': list(range(2,11)), 'wcss': wcss}

def perform_kmeans(rfm_df, n_clusters=5):
  """
  Perform K-means clustering on RFM scores

  Args:
    rfm_df: DataFrame with RFM scores of customers
    n_clusters: Number of clusters to create (default = 5)
  
  Returns:
    DataFrame with added 'Cluster' column
  """
  # Get RFM scores
  X = rfm_df[['R_score', 'F_score', 'M_score']].values

  # Run K-means
  kmeans = KMeans(n_clusters=n_clusters)
  clusters = kmeans.fit_predict(X)

  # Add 'Cluster' column
  result_df = rfm_df.copy()
  result_df['Cluster'] = clusters

  return result_df

def label_segments(rfm_df):
  """
  Label clusters based on their actual RFM characteristics
  Data-driven approach - labels based on what clusters actually are

  Args:
    rfm_df: DataFrame with RFM scores of customers

  Returns:
    DataFrame with Segment additional column
  """
  result_df = rfm_df.copy()
  
  # Get actual cluster statistics
  cluster_stats = rfm_df.groupby('Cluster').agg({
    'R_score': 'mean',
    'F_score': 'mean',
    'M_score': 'mean',
    'Monetary': ['mean', 'sum'],
    'Customer ID': 'count'
  }).round(2)
  
  # Flatten column names
  cluster_stats.columns = ['Avg_R', 'Avg_F', 'Avg_M', 'Avg_Monetary', 'Total_Revenue', 'Count']
  
  # Sort by revenue to identify top segments
  cluster_stats = cluster_stats.sort_values('Total_Revenue', ascending=False)
  
  # Label based on actual characteristics
  cluster_to_segment = {}
  
  for idx, (cluster_id, row) in enumerate(cluster_stats.iterrows()):
    r, f, m = row['Avg_R'], row['Avg_F'], row['Avg_M']
    revenue = row['Total_Revenue']
    
    # Top revenue cluster with high R, F, M = Champions
    if idx == 0 and r >= 4 and f >= 4 and m >= 4:
        cluster_to_segment[cluster_id] = 'Champions'
    
    # High revenue but low recency = Cannot Lose Them
    elif idx <= 1 and r < 2 and f >= 4 and m >= 4:
        cluster_to_segment[cluster_id] = 'Cannot Lose Them'
    
    # High recency, low frequency = New Customers
    elif r >= 4 and f < 2:
        cluster_to_segment[cluster_id] = 'New Customers'
    
    # Low recency, high frequency = At Risk
    elif r < 3 and f >= 3:
        cluster_to_segment[cluster_id] = 'At Risk'
    
    # High R, F but medium M = Loyal Customers
    elif r >= 4 and f >= 4 and m < 4:
        cluster_to_segment[cluster_id] = 'Loyal Customers'
    
    # Low everything = Lost/Hibernating
    elif r < 2 and f < 2 and m < 2:
        cluster_to_segment[cluster_id] = 'Lost'
    elif r < 3 and f < 3 and m < 3:
        cluster_to_segment[cluster_id] = 'Hibernating'
    
    # Medium everything = Promising
    elif 2 <= r < 4 and 2 <= f < 4 and 2 <= m < 4:
        cluster_to_segment[cluster_id] = 'Promising'
    
    # High R, medium F = Potential Loyalists
    elif r >= 4 and 2 <= f < 4:
        cluster_to_segment[cluster_id] = 'Potential Loyalists'
    
    # Medium R, low F = Need Attention
    elif 2 <= r < 4 and f < 3:
        cluster_to_segment[cluster_id] = 'Need Attention'
    
    # Low R, medium F = About to Sleep
    elif r < 3 and 2 <= f < 4:
        cluster_to_segment[cluster_id] = 'About to Sleep'
    
    # Default: label by position if nothing matches
    else:
        if idx == 0:
            cluster_to_segment[cluster_id] = 'Top Segment'
        elif idx == 1:
            cluster_to_segment[cluster_id] = 'Second Segment'
        else:
            cluster_to_segment[cluster_id] = f'Segment_{cluster_id}'
  
  result_df['Segment'] = result_df['Cluster'].map(cluster_to_segment)
  return result_df