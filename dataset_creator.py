import pandas as pd
import random
from datetime import datetime, timedelta

data = []
start_date = datetime(2026, 1, 1)

for i in range(1500):
    timestamp = start_date + timedelta(minutes=random.randint(0, 525600))
    status = random.choices(
        ["Success", "Failure"],
        weights=[0.88, 0.12]
    )[0]

    data.append({
        "transaction_id": i + 1,
        "timestamp": timestamp,
        "amount": round(random.uniform(50, 5000), 2),
        "status": status
    })

df = pd.DataFrame(data)
df.to_csv("online_payments_2026.csv", index=False)

print("Dataset generated: online_payments_2026.csv")