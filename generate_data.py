import pandas as pd
import numpy as np
from pathlib import Path

def load_tickets_raw(path="data/tickets_raw.csv"):
    return pd.read_csv(path)

def load_messages_raw(path="data/messages_raw.csv"):
    return pd.read_csv(path)

def generate_data(n=200, seed=0):
    np.random.seed(seed)
    Path("data").mkdir(exist_ok=True)
    tickets = pd.DataFrame({
        'ticket_id': range(1, n+1),
        'order_id': [f"ORD{i:04d}" for i in range(1, n+1)],
        'order_value': np.random.randint(100, 1000, n),
        'delay_minutes': np.random.randint(0, 90, n),
        'refund_asked': np.random.randint(0, 2, n),
        'customer_message': ['my order is late']*n
    })
    messages = pd.DataFrame({
        'ticket_id': range(1, n+1),
        'message': ['my order is late']*n
    })
    tickets.to_csv("data/tickets_raw.csv", index=False)
    messages.to_csv("data/messages_raw.csv", index=False)
    return tickets, messages

if __name__ == "__main__":
    t, m = generate_data()
    print(t.head())
    print(t.shape)