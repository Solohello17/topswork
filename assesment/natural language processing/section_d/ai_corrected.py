# Sentiment classification of food delivery reviews

import re

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

stop_words = set(stopwords.words("english")) - {"no", "not", "nor"}
stemmer = PorterStemmer()


def preprocess(review):
    tokens = re.findall(r"[a-z]+", review.lower())
    return " ".join(stemmer.stem(word) for word in tokens if word not in stop_words)


reviews = [
    ("The food was delicious and hot", "Positive"),
    ("Very fast delivery and great service", "Positive"),
    ("Loved the biryani, amazing taste", "Positive"),
    ("Fresh food with neat packaging", "Positive"),
    ("The rider was polite and quick", "Positive"),
    ("Excellent pizza, I will order again", "Positive"),
    ("Great value for money", "Positive"),
    ("The dessert was tasty and fresh", "Positive"),
    ("Arrived on time and still warm", "Positive"),
    ("Good portion and great flavour", "Positive"),
    ("The food was cold and stale", "Negative"),
    ("Very late delivery and bad service", "Negative"),
    ("Worst biryani, no taste at all", "Negative"),
    ("Damaged packaging and spilled food", "Negative"),
    ("The rider was rude and slow", "Negative"),
    ("Terrible pizza, never ordering again", "Negative"),
    ("Too expensive and not worth it", "Negative"),
    ("The dessert was sour and bad", "Negative"),
    ("Arrived late and completely cold", "Negative"),
    ("Small portion and poor flavour", "Negative"),
]

texts = [preprocess(text) for text, label in reviews]
labels = [label for text, label in reviews]

model = make_pipeline(TfidfVectorizer(), LogisticRegression())

# Average over 5 splits, because one small test set can mislead
scores = cross_val_score(model, texts, labels, cv=5)
print("Accuracy of each fold:", scores.round(2))
print("Average accuracy:", round(scores.mean(), 2))

# Train on all reviews before predicting new ones
model.fit(texts, labels)
vocabulary = model[0].vocabulary_

print("\nEnter three new reviews")
number = 1
while number <= 3:
    words = preprocess(input(f"Review {number}: "))

    # Without a known word the model would only be guessing
    if not any(word in vocabulary for word in words.split()):
        print("No known words in this review. Please try again.")
        continue

    print("Sentiment:", model.predict([words])[0])
    number += 1
