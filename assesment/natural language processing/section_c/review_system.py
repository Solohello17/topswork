# Section C - Food Delivery Review Intelligence System

import os
import sys
from collections import Counter

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

from training_data import TRAINING_DATA

# Reuse the preprocessing function written in Section B
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "section_b"))
from task1_preprocessor import preprocess  # noqa: E402

MIN_SAMPLES = 20
CATEGORIES = ["Delivery", "Food Quality", "App", "General"]


def train_models():
    """Return the sentiment and category models, or None if data is too small."""
    sentiments = [row[1] for row in TRAINING_DATA]
    categories = [row[2] for row in TRAINING_DATA]

    if len(TRAINING_DATA) < MIN_SAMPLES or len(set(sentiments)) < 2 or len(set(categories)) < 2:
        return None

    texts = [preprocess(row[0]) for row in TRAINING_DATA]
    sentiment_model = make_pipeline(TfidfVectorizer(), LogisticRegression())
    category_model = make_pipeline(TfidfVectorizer(), LogisticRegression())
    sentiment_model.fit(texts, sentiments)
    category_model.fit(texts, categories)
    return sentiment_model, category_model


def read_and_classify(models):
    """Ask for a review and return (clean text, sentiment, category)."""
    if models is None:
        print(f"Cannot classify: at least {MIN_SAMPLES} labelled training samples "
              "with both sentiments and two or more categories are needed.")
        return None

    text = preprocess(input("Enter the review: "))
    if not text:
        print("The review has no usable words. Please write more.")
        return None

    sentiment_model, category_model = models

    # If no word was seen in training, the model would only be guessing
    if sentiment_model[0].transform([text]).nnz == 0:
        print("Note: no known words in this review, so the result is unreliable.")

    sentiment = sentiment_model.predict([text])[0]
    category = category_model.predict([text])[0]
    print("Sentiment:", sentiment)
    print("Category :", category)
    return text, sentiment, category


def show_report(reviews):
    print("\n--- Summary Report ---")
    print("Total reviews added:", len(reviews))

    sentiments = Counter(review[1] for review in reviews)
    for label in ["Positive", "Negative"]:
        print(f"  {label}: {sentiments[label]}")

    print("Issue categories:")
    categories = Counter(review[2] for review in reviews)
    for label in CATEGORIES:
        print(f"  {label}: {categories[label]}")

    words = Counter(word for review in reviews for word in review[0].split())
    print("Top 5 words (stemmed):")
    if not words:
        print("  No reviews added yet.")
    for word, count in words.most_common(5):
        print(f"  {word}: {count}")


def main():
    models = train_models()
    reviews = []

    while True:
        print("\n===== Review Intelligence System =====")
        print("1. Add a new review")
        print("2. Classify a review")
        print("3. View summary report")
        print("4. Exit")

        try:
            choice = input("Enter your choice: ").strip()
            if choice in ["1", "2"]:
                result = read_and_classify(models)
                if choice == "1" and result is not None:
                    reviews.append(result)
                    print("Review added.")
            elif choice == "3":
                show_report(reviews)
            elif choice == "4":
                break
            else:
                print("Invalid choice. Enter 1 to 4.")
        except (EOFError, KeyboardInterrupt):
            break

    print("Goodbye!")


if __name__ == "__main__":
    main()
