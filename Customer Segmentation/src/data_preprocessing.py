import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess_data(file_path):
    df = pd.read_csv(file_path)

    features = df[['Age', 'AnnualIncome', 'SpendingScore']]

    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    return df, scaled_features