# Section B - Task 4: Naive Bayes vs Logistic Regression for sentiment

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from task1_preprocessor import preprocess

positive = [
    "The food was delicious and hot",
    "Very fast delivery, great service",
    "Loved the biryani, amazing taste",
    "Fresh food and neat packaging",
    "The delivery agent was polite and quick",
    "Excellent pizza, will order again",
    "Great value for money",
    "The dessert was tasty and fresh",
    "Arrived on time and still warm",
    "Good portion size and great flavour",
    "The app is easy to use and fast",
    "Best burger I have had, loved it",
    "Friendly rider and quick delivery",
    "The paneer was soft and tasty",
    "Happy with the quality, excellent meal",
    "Nice food, good service",
    "Super quick and the food was amazing",
    "Perfectly cooked chicken, very good",
]

negative = [
    "The food was cold and stale",
    "Very late delivery, bad service",
    "Worst biryani, no taste at all",
    "Packaging was damaged and food spilled",
    "The delivery agent was rude",
    "Terrible pizza, will not order again",
    "Too expensive and not worth it",
    "The dessert was sour and bad",
    "Arrived late and completely cold",
    "Small portion and poor flavour",
    "The app keeps crashing, very slow",
    "Burger was dry and tasteless",
    "Order was wrong and the rider did not help",
    "The paneer was hard and smelled bad",
    "Unhappy with the quality, awful meal",
    "Poor food and horrible service",
    "Waited forever and the food was spoiled",
    "Undercooked chicken, very disappointing",
]

texts = [preprocess(review) for review in positive + negative]
labels = ["Positive"] * len(positive) + ["Negative"] * len(negative)

X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=0.25, random_state=42, stratify=labels
)

pipelines = {
    "Naive Bayes": Pipeline([("tfidf", TfidfVectorizer()), ("model", MultinomialNB())]),
    "Logistic Regression": Pipeline([("tfidf", TfidfVectorizer()),
                                     ("model", LogisticRegression())]),
}

results = {}
for name, pipeline in pipelines.items():
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)
    results[name] = {
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions, pos_label="Positive"),
        "Recall": recall_score(y_test, predictions, pos_label="Positive"),
        "F1-score": f1_score(y_test, predictions, pos_label="Positive"),
    }

print(f"Train reviews: {len(X_train)}   Test reviews: {len(X_test)}")
print("Precision, recall and F1-score are for the Positive class.\n")
print(pd.DataFrame(results).round(3))

# Deploy: Logistic Regression - the scores tie here, but it does not assume independent words (retest on more data)
