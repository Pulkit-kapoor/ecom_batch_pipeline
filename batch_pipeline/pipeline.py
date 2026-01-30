from batch_pipeline.extract.read_csv import read_csv_files
from batch_pipeline.transform.clean_orders import clean_orders
from batch_pipeline.transform.enrich_orders import enrich_orders
from batch_pipeline.load.write_parquet import write_parquet
import yaml

def run_pipeline():
    with open("config/config.yaml") as f:
        config = yaml.safe_load(f)

    orders, customers, products = read_csv_files(config["paths"]["raw_data"])
    orders_clean = clean_orders(orders)
    enriched = enrich_orders(orders_clean, customers, products)

    write_parquet(
        enriched,
        config["paths"]["processed_data"],
        config["output"]["partition_by"]
    )
