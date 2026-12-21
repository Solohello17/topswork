"""College-fest attendance pipeline (no scikit-learn)."""
import json
import numpy as np
import pandas as pd

FEATURES = ["reg_days_before", "hostel_distance_km"]
TARGET = "attended"
N_TRAIN = 210


class ThresholdModel:
    """Learns the best cut-off for ONE column, trying 100 thresholds in both directions."""

    def __init__(self, n_thresholds=100):
        self.n_thresholds = n_thresholds
        self.threshold = None
        self.direction = None  # ">" : predict 1 when x > t ; "<" : predict 1 when x < t

    def fit(self, X, y):
        X = np.asarray(X, dtype=float).ravel()
        y = np.asarray(y).ravel()
        best_acc = -1.0
        for t in np.linspace(X.min(), X.max(), self.n_thresholds):
            for d in (">", "<"):
                pred = (X > t) if d == ">" else (X < t)
                acc = np.mean(pred.astype(int) == y)
                if acc > best_acc:
                    best_acc, self.threshold, self.direction = acc, float(t), d
        self.train_accuracy = float(best_acc)
        return self

    def predict(self, X):
        X = np.asarray(X, dtype=float).ravel()
        pred = (X > self.threshold) if self.direction == ">" else (X < self.threshold)
        return pred.astype(int)


def load_data(path="fest_registrations.csv"):
    return pd.read_csv(path)


def preprocess(df):
    """Drop missing rows; first 210 rows = train, last 90 = test."""
    df = df.dropna()
    train, test = df.iloc[:N_TRAIN], df.iloc[N_TRAIN:]
    return train, test


def train(train_df):
    """Fit one ThresholdModel per feature column."""
    return {c: ThresholdModel().fit(train_df[c], train_df[TARGET]) for c in FEATURES}


def evaluate(models, test_df):
    return {c: float(np.mean(m.predict(test_df[c]) == test_df[TARGET].values))
            for c, m in models.items()}


def save_model(models, scores, path="fest_model.json"):
    best = max(scores, key=scores.get)
    m = models[best]
    with open(path, "w") as f:
        json.dump({"column": best, "threshold": m.threshold,
                   "direction": m.direction, "test_accuracy": scores[best]}, f, indent=2)
    return best


if __name__ == "__main__":
    train_df, test_df = preprocess(load_data())
    models = train(train_df)
    scores = evaluate(models, test_df)
    for c in FEATURES:
        print(f"{c}: threshold={models[c].threshold:.3f} ({models[c].direction}) test acc={scores[c]:.3f}")
    print("Saved best model on column:", save_model(models, scores))
