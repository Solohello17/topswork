# Section B - Task 1: Food Review Text Preprocessor

import re

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# These change the meaning of a review ("not good"), so they are kept
NEGATIONS = {"no", "not", "nor"}
STOP_WORDS = set(stopwords.words("english")) - NEGATIONS
stemmer = PorterStemmer()


def preprocess(review):
    """Return the cleaned, stemmed version of a raw review."""
    text = review.lower()
    text = re.sub(r"['’]", "", text)           # didn't -> didnt
    text = re.sub(r"[^a-z0-9\s]", " ", text)   # punctuation and emojis

    tokens = text.split()                      # also removes extra spaces
    words = [stemmer.stem(word) for word in tokens if word not in STOP_WORDS]
    return " ".join(words)


if __name__ == "__main__":
    samples = [
        "The biryani was AMAZING!!! Delivered   in 20 minutes :)",
        "My food arrived cold and late... not happy at all.",
        "The app keeps crashing while I'm trying to pay!!",
    ]
    for sample in samples:
        print("Raw    :", sample)
        print("Cleaned:", preprocess(sample))
        print()
