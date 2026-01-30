import pandas as pd
from batch_pipeline.transform.clean_orders import clean_orders

def test_remove_cancelled_orders():
    df = pd.DataFrame({
        "order_id": [1, 2],
        "order_status": ["completed", "cancelled"],
        "quantity": [1, 1]
    })

    result = clean_orders(df)
    assert len(result) == 1
