def enrich_orders(orders, customers, products):
    df = orders.merge(customers, on="customer_id", how="left")
    df = df.merge(products, on="product_id", how="left")

    df["total_order_value"] = df["quantity"] * df["price"]
    return df
