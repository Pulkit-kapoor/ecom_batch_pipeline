import pandas as pd
from pathlib import Path

def read_csv_files(raw_path: str):
    raw_path = Path(raw_path)

    orders = pd.read_csv(raw_path / "orders.csv")
    customers = pd.read_csv(raw_path / "customers.csv")
    products = pd.read_csv(raw_path / "products.csv")

    return orders, customers, products
