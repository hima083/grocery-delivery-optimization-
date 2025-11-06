# Grocery Delivery Route Optimization 🚛

## 📌 Overview
This project focuses on optimizing grocery delivery routes using distributed computation with **Apache Spark** and **GraphX**.
By modeling delivery points as graph vertices and routes as edges, it applies shortest path algorithms to minimize total travel distance and improve efficiency.

## ⚙️ Tech Stack
- Python
- Apache Spark (RDD + DataFrame APIs)
- GraphX (Shortest Path Algorithm)
- Pandas, NumPy

## 🚀 How to Run
```bash
pip install -r requirements.txt
python src/data_ingestion.py
python src/preprocessing.py
python src/graph_build.py
python src/route_optimization.py
```
