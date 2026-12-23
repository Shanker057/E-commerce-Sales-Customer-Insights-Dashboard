
import pandas as pd
import plotly.express as px

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Load K-Means results
df = pd.read_csv(
    "data/processed/kmeans_customer_segments.csv"
)

# Select RFM columns
features = df[["Recency", "Frequency", "Monetary"]].copy()

# Apply log transformation
import numpy as np

features["Frequency"] = np.log1p(features["Frequency"])
features["Monetary"] = np.log1p(features["Monetary"])

# Standardize data
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# Convert 3 dimensions into 2 dimensions
pca = PCA(n_components=2)
pca_result = pca.fit_transform(scaled_features)

# Add PCA columns
df["PCA1"] = pca_result[:, 0]
df["PCA2"] = pca_result[:, 1]

# Create scatter plot
fig = px.scatter(
    df,
    x="PCA1",
    y="PCA2",
    color=df["Cluster"].astype(str),
    title="K-Means Customer Segmentation",
    labels={
        "PCA1": "Customer Dimension 1",
        "PCA2": "Customer Dimension 2",
        "color": "Customer Cluster"
    },
    opacity=0.6
)

fig.update_layout(
    template="plotly_white"
)

# Save graph
fig.write_html("kmeans_cluster_visualization.html")

fig.show()

print("K-Means visualization created successfully!")
