import json
import random
from datetime import datetime, timedelta

categories = ["food", "electronics", "transport", "shopping", "health"]

def generate_transaction(user_id):
    return {
        "user_id": user_id,
        "amount": round(random.uniform(5, 500), 2),
        "category": random.choice(categories),
        "timestamp": (datetime.now() - timedelta(days=random.randint(0, 365))).isoformat(),
        "is_fraud": random.choice([0, 0, 0, 1])  # 25% fraude simulado
    }

data = []

for user in range(1, 1001):  # 1000 usuarios
    for _ in range(random.randint(20, 50)):
        data.append(generate_transaction(user))

with open("data/raw/transactions.json", "w") as f:
    json.dump(data, f, indent=2)

print("Dataset generado ✔")