import pandas as pd
from sqlalchemy import create_engine
from faker import Faker
import random
import json
from datetime import datetime

engine = create_engine("postgresql://admin:admin@localhost:5432/analytics")
fake = Faker()

def generate_users(n=50):
    return pd.DataFrame({
        "user_id": range(1, n+1),
        "email": [fake.email() for _ in range(n)],
        "country": [fake.country() for _ in range(n)],
        "created_at": [datetime.now() for _ in range(n)]
    })

def generate_accounts(users):
    return pd.DataFrame({
        "account_id": range(1, len(users)+1),
        "user_id": users["user_id"],
        "plan_name": [random.choice(["free", "pro"]) for _ in range(len(users))],
        "status": ["active"] * len(users),
        "start_date": [datetime.now()] * len(users),
        "end_date": [None] * len(users)
    })

def generate_payments(accounts):
    return pd.DataFrame({
        "payment_id": range(1, len(accounts)+1),
        "account_id": accounts["account_id"],
        "amount": [random.randint(10, 100) for _ in range(len(accounts))],
        "currency": ["USD"] * len(accounts),
        "payment_date": [datetime.now()] * len(accounts),
        "payment_status": [random.choice(["success", "failed"]) for _ in range(len(accounts))]
    })

def generate_events(n=100):
    events = []
    for i in range(n):
        event = {
            "event_id": i,
            "event_time": str(datetime.now()),
            "user_id": random.choice([None, random.randint(1, 50)]),  # missing user_id
            "session_id": random.randint(1000, 2000),
            "event_type": random.choice(["click", "view", "invalid"]),  # bad value
            "device_type": random.choice(["mobile", "web"]),
            "page_name": random.choice(["home", "product"]),
            "ingestion_time": str(datetime.now())
        }
        events.append(event)

    return pd.DataFrame(events)

def load():
    users = generate_users()
    accounts = generate_accounts(users)
    payments = generate_payments(accounts)
    events = generate_events()

    users.to_sql("raw_users", engine, if_exists="replace", index=False)
    accounts.to_sql("raw_accounts", engine, if_exists="replace", index=False)
    payments.to_sql("raw_payments", engine, if_exists="replace", index=False)
    events.to_sql("raw_events", engine, if_exists="replace", index=False)

    print("Data loaded successfully!")

if __name__ == "__main__":
    load()