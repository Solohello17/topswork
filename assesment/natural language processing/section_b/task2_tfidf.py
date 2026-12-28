# Section B - Task 2: TF-IDF Vectoriser for Menu Reviews

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

reviews = [
    "The paneer tikka was delicious and fresh",
    "Pizza arrived cold and the cheese was hard",
    "The burger was okay, nothing special",
    "Loved the spicy chicken biryani, great portion",
    "Noodles were oily and tasteless",
    "Dosa was crispy and the chutney was tasty",
    "The dessert was average for the price",
    "Terrible soup, it was watery and salty",
]

vectorizer = TfidfVectorizer(stop_words="english")
matrix = vectorizer.fit_transform(reviews)

table = pd.DataFrame(
    matrix.toarray(),
    columns=vectorizer.get_feature_names_out(),
    index=[f"Review {i}" for i in range(1, len(reviews) + 1)],
)

pd.set_option("display.width", 100)
pd.set_option("display.max_columns", None)
print(table.round(2))

print("\nTop 3 words in each review")
for name, row in table.iterrows():
    top = row[row > 0].sort_values(ascending=False).head(3)
    words = ", ".join(f"{word} ({score:.3f})" for word, score in top.items())
    print(f"{name}: {words}")
