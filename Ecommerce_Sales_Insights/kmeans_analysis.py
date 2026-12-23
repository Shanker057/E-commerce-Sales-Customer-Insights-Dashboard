
import pandas as pd
import numpy as np
import os

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Load RFM dataset
df = pd.read_csv(
    "data/processed/rfm_customer_analysis.csv"
)

# Select RFM features
features = df[["Recency", "Frequency", "Monetary"]].copy()

# Reduce the effect of highly skewed values
features["Frequency"] = np.log1p(features["Frequency"])
features["Monetary"] = np.log1p(features["Monetary"])

# Standardize the features
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# Apply K-Means clustering
kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(scaled_features)

# Calculate silhouette score
score = silhouette_score(
    scaled_features,
    df["Cluster"]
)

# Cluster summary
cluster_summary = df.groupby("Cluster").agg(
    total_customers=("customer_unique_id", "count"),
    avg_recency=("Recency", "mean"),
    avg_frequency=("Frequency", "mean"),
    avg_monetary=("Monetary", "mean")
).reset_index()

print("\n========== K-MEANS CUSTOMER SEGMENTATION ==========")

print("\nCluster Summary:")
print(cluster_summary.to_string(index=False))

print("\nSilhouette Score:", round(score, 4))

# Save results
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/kmeans_customer_segments.csv",
    index=False
)

cluster_summary.to_csv(
    "data/processed/kmeans_cluster_summary.csv",
    index=False
)

print("\nK-Means clustering completed successfully!")
