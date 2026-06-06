import pandas as pd
import pickle
from datetime import datetime, timezone
from sklearn.ensemble import RandomForestClassifier
from features import load_and_prepare, build_features
from train import train_model, split_data

LOG_PATH = 'data/prediction_log.csv'

def make_prediction():
    df = load_and_prepare()
    features = build_features(df)

    train, _ = split_data(features)
    model = train_model(train)

    latest = features.drop(columns='target').iloc[[-1]]
    latest_time = latest.index[0]
    
    prediction = model.predict(latest)[0]
    probability = model.predict_proba(latest)[0][prediction]

    direction = 'UP' if prediction == 1 else 'DOWN'

    log_entry ={
        'predicted_at': datetime.now(timezone.utc),
        'last_data_point': latest_time,
        'prediction': direction,
        'confidence': round(probability, 4),
        'actual': None
    }

    log_df = pd.DataFrame([log_entry])

    try:
        existing = pd.read_csv(LOG_PATH)
        updated = pd.concat([existing, log_df], ignore_index=True)
    except FileNotFoundError:
        updated = log_df

    updated.to_csv(LOG_PATH, index=False)
    print(f"Prediction: BTC will go {direction}")
    print(f"Confidence: {probability:.1%}")
    print(f"Based on data up to: {latest_time}")
    print(f"Logged to {LOG_PATH}")

if __name__ == '__main__':
    make_prediction()