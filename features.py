import pandas as pd
import numpy as np

def load_tickets_raw(path="data/tickets_raw.csv"):
    return pd.read_csv(path)

def load_messages_raw(path="data/messages_raw.csv"):
    return pd.read_csv(path)

def build_features(tickets, messages=None):
    df = tickets.copy()
    df['is_late'] = (df['delay_minutes'] > 30).astype(int)
    df['is_high_value'] = (df['order_value'] > 500).astype(int)
    df['is_urgent'] = ((df['delay_minutes'] > 45) | (df['refund_asked'] == 1)).astype(int)
    df['message_length'] = df['customer_message'].astype(str).str.len()
    df['has_refund_word'] = df['customer_message'].str.contains('refund', case=False, na=False).astype(int)
    return df

def make_features():
    return build_features(load_tickets_raw(), load_messages_raw())

if __name__ == "__main__":
    df = make_features()
    print(df.head(10))
    print(df.shape)
    df.to_csv("data/tickets_features.csv", index=False)
    print("Saved to data/tickets_features.csv")