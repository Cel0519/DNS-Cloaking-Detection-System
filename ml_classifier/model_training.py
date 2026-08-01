# ml_classifier/model_training.py
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from feature_extraction import extract_features

def train_model():
    # Load features and labels
    feature_df, labels = extract_features("datasets/bulk_dns_results.csv")

    X = feature_df[['Num_Unique_IPs', 'Error_Count', 'Num_DNS_Servers']]
    y = labels

    # Split data into train/test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    # Train Random Forest
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    print("\n=== Classification Report ===")
    print(classification_report(y_test, y_pred))

    # Save model if you want later (optional)
    # import joblib
    # joblib.dump(model, "ml_classifier/dns_cloaking_model.pkl")

if __name__ == "__main__":
    train_model()
