
from pathlib import Path
import pandas as pd
import random

random.seed(42)

Path("data").mkdir(exist_ok=True)

accounts = []

for i in range(100):
    accounts.append({
        "Bank ID": 1,
        "Account Number": f"ACC{i:04d}",
        "Entity ID": i,
        "Entity Name": f"Individual {i}",
        "Bank Name": "USA Bank"
    })

pd.DataFrame(accounts).to_csv(
    "data/HI-Small_accounts.csv", index=False
)

transactions = []

for i in range(1000):
    sender, receiver = random.sample(accounts, 2)
    amount = round(random.uniform(100, 20000), 2)

    transactions.append([
        pd.Timestamp("2022-09-01") + pd.Timedelta(minutes=i),
        sender["Bank ID"],
        sender["Account Number"],
        receiver["Bank ID"],
        receiver["Account Number"],
        amount,
        "US Dollar",
        amount,
        "US Dollar",
        "Wire"
    ])

columns = [
    "Timestamp",
    "From Bank",
    "Account",
    "To Bank",
    "Account",
    "Amount Received",
    "Receiving Currency",
    "Amount Paid",
    "Payment Currency",
    "Payment Format"
]

pd.DataFrame(transactions, columns=columns).to_csv(
    "data/HI-Small_Trans.csv", index=False
)

print("Generated 100 accounts and 1000 transactions.")
