# Sentiment classification of food delivery reviews

import re

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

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

X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=0.25, random_state=42, stratify=labels
)

vectorizer = TfidfVectorizer()
model = LogisticRegression()
model.fit(vectorizer.fit_transform(X_train), y_train)

predictions = model.predict(vectorizer.transform(X_test))
print("Test accuracy:", round(accuracy_score(y_test, predictions), 2))

print("\nEnter three new reviews")
for number in range(1, 4):
    review = input(f"Review {number}: ")
    result = model.predict(vectorizer.transform([preprocess(review)]))[0]
    print("Sentiment:", result)
