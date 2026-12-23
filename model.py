import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from src.features import make_features

def train_model():
    df = make_features()
    df['needs_human'] = ((df['is_urgent'] == 1) & (df['is_high_value'] == 1)).astype(int)
    X = df[['order_value','delay_minutes','refund_asked','is_late','is_high_value','is_urgent']]
    y = df['needs_human']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    print("Accuracy:", acc)
    print(classification_report(y_test, model.predict(X_test)))
    return model, acc

if __name__ == "__main__":
    train_model()