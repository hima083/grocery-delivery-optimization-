import pandas as pd
import numpy as np
import os

def generate_sample_locations(path='data/delivery_locations.csv', n=30, seed=42):
    # generate synthetic lat/lon around a city center (Hyderabad ~ 17.3850 N, 78.4867 E)
    np.random.seed(seed)
    center_lat, center_lon = 17.3850, 78.4867
    # small random offsets in degrees (~ few km)
    lats = center_lat + 0.05 * (np.random.rand(n) - 0.5)
    lons = center_lon + 0.05 * (np.random.rand(n) - 0.5)
    df = pd.DataFrame({'location_id': [f'LOC_{i+1}' for i in range(n)],
                       'latitude': lats,
                       'longitude': lons,
                       'demand': np.random.randint(1,5,size=n)})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Wrote sample {n} locations to {path}")

if __name__ == '__main__':
    generate_sample_locations()
