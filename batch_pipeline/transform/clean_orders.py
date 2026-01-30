def clean_orders(orders_df):
    orders_df = orders_df.drop_duplicates(subset=["order_id"])
    orders_df = orders_df[orders_df["order_status"] == "completed"]
    orders_df = orders_df[orders_df["quantity"] > 0]
    return orders_df
