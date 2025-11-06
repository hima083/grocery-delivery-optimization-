import pandas as pd
import numpy as np
from src.preprocess_local import read_locations_local
from math import inf

def nearest_neighbor_route(df, start_idx=0):
    # df contains columns: location_id, latitude, longitude
    n = len(df)
    visited = [False]*n
    route = []
    current = start_idx
    route.append(df.loc[current,'location_id'])
    visited[current] = True
    def hav(lat1,lon1,lat2,lon2):
        # simple euclidean on lat-lon degrees ~ OK for small areas
        return ((lat1-lat2)**2 + (lon1-lon2)**2)**0.5
    for _ in range(n-1):
        best = None
        best_dist = inf
        for j in range(n):
            if not visited[j]:
                d = hav(df.loc[current,'latitude'], df.loc[current,'longitude'],
                        df.loc[j,'latitude'], df.loc[j,'longitude'])
                if d < best_dist:
                    best_dist = d
                    best = j
        visited[best] = True
        route.append(df.loc[best,'location_id'])
        current = best
    return route

def plan_routes_greedy(csv_path='data/delivery_locations.csv', drivers=3):
    df = pd.read_csv(csv_path)
    # simple split: cluster by nearest neighbor seeds
    n = len(df)
    per = max(1, n // drivers)
    routes = []
    used = set()
    idx = 0
    for d in range(drivers):
        if idx>=n:
            break
        sub = df.iloc[idx: idx+per].reset_index(drop=True)
        route = nearest_neighbor_route(sub, start_idx=0)
        routes.append(route)
        idx += per
    return routes

if __name__ == '__main__':
    routes = plan_routes_greedy()
    print('Planned routes:')
    for i,r in enumerate(routes,1):
        print(f'Driver {i}:', ' -> '.join(r))
