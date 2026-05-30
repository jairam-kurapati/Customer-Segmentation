from src.data_preprocessing import preprocess_data
from src.clustering import find_clusters
from src.pca_visualization import visualize_pca
from src.customer_profiles import create_profiles

df, scaled_data = preprocess_data(
    "data/customers.csv"
)

labels = find_clusters(
    scaled_data
)

visualize_pca(
    scaled_data,
    labels
)

result = create_profiles(
    df,
    labels
)

print(result.head())