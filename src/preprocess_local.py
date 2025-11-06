import pandas as pd

def read_locations_local(path='data/delivery_locations.csv'):
    return pd.read_csv(path)
