import pandas as pd
import json
import uuid

df = pd.read_csv("Brigade_Bangalore_10_April_26 (1)bc6219c.csv")

count = 0

with open("purchase_events.jsonl", "w") as f:

    for _, row in df.iterrows():

        event = {
            "event_id": str(uuid.uuid4()),
            "visitor_id": f"CUST_{row['customer_number']}",
            "event_type": "PURCHASE",
            "store_id": row["store_id"],
            "timestamp": f"{row['order_date']} {row['order_time']}",
            "product_name": row["product_name"],
            "amount": row["total_amount"]
        }

        f.write(json.dumps(event) + "\n")
        count += 1

print("Purchase Events Created:", count)