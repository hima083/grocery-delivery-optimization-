# Grocery Delivery Route Optimization 🚛

## Overview
Distributed-capable pipeline that ingests delivery location data, computes pairwise distances, and generates optimized
routes using a simple greedy algorithm. The heavy pairwise distance computation is implemented with PySpark; the route
planner uses a local greedy heuristic so it's easy to run during interviews and demos.

## Contents
- data/: input CSVs
- src/: pipeline code (data ingestion, preprocessing, graph building, routing)
- utils/: spark session helper
- notebooks/: demo notebook
- results/: output routes

## Quick start (demo-friendly)
1. (Optional) Install dependencies:
   pip install -r requirements.txt
2. Generate sample locations:
   python src/data_ingestion.py
3. Build distances with Spark (requires pyspark):
   python -c "from src.preprocessing import load_locations_csv; from src.graph_build import build_edge_distances; _, sdf = load_locations_csv(); edges = build_edge_distances(sdf); edges.show(5)"
4. Plan routes (no Spark needed):
   python src/route_optimization.py

## Notes
- For large datasets, use the Spark-based edge computation then run advanced distributed optimization strategies.
- The current route planner is a demo greedy heuristic; for production consider VRP solvers (OR-Tools) or clustering + TSP solvers.
