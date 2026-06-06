import pandas as pd 
from sklearn. ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from features import load_and_prepare, build_features

TRAIN_CUTOFF = '2026-05-28'

def split_data(features):
    train = features[features.index < TRAIN_CUTOFF]
    test = features[features.index >= TRAIN_CUTOFF]
    return train, test

def train_model(train):
    X = train.drop(columns='target')
    y = train['target']
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
    model.fit(X, y)
    return model

def evaluate(model, test):
    X = test.drop(columns='target')
    y = test['target']
    predictions = model.predict(X)
    print(classification_report(y, predictions))
    return predictions

if __name__ == '__main__':
    df = load_and_prepare()
    features = build_features(df)
    train, test = split_data(features)
    print(f"Train rows: {len(train)}")
    print(f"Test rows: {len(test)}")
    model = train_model(train)
    print("\nModel Evaluation:")
    evaluate(model, test)
    importances = pd.Series(
        model.feature_importances_,
        index=features.drop(columns='target').columns
    ).sort_values(ascending=False)
    print("\nFeature Importance:")
    print(importances)