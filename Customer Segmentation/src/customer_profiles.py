import pandas as pd

def create_profiles(df, labels):

    df['Cluster'] = labels

    df.to_csv(
        'outputs/customer_segments.csv',
        index=False
    )

    return df