# Section B - Task 3: Complaint Category Classifier with Naive Bayes

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

from task1_preprocessor import preprocess

complaints = {
    "Delivery": [
        "My order is very late",
        "The delivery agent went to the wrong address",
        "I have been waiting an hour for my delivery",
        "The rider did not call and left",
        "Order marked delivered but I never received it",
        "Delivery took too long today",
        "The delivery boy was rude at the door",
        "Where is my order, it has not arrived",
        "Rider is stuck at the same place for thirty minutes",
        "My parcel was delivered to my neighbour",
    ],
    "Food Quality": [
        "The food was cold and stale",
        "My biryani had a hair in it",
        "The paneer smelled bad and tasted sour",
        "The pizza was completely burnt",
        "Chicken was raw and undercooked",
        "The curry was too salty to eat",
        "The bread was hard and dry",
        "I got food poisoning after eating this meal",
        "The salad was not fresh",
        "Rice was soggy and tasteless",
    ],
    "App": [
        "The app crashes when I open it",
        "Payment failed but money was deducted",
        "I cannot log in to my account",
        "The coupon code is not working in the app",
        "The app is very slow and freezes",
        "OTP is not coming for login",
        "The tracking screen does not load",
        "I am unable to add items to the cart",
        "The app shows an error at checkout",
        "Search button in the app does nothing",
    ],
}

texts = []
labels = []
for label, items in complaints.items():
    for item in items:
        texts.append(preprocess(item))
        labels.append(label)

train_texts, test_texts, y_train, y_test = train_test_split(
    texts, labels, test_size=0.2, random_state=42, stratify=labels
)

# TF-IDF is learned from the training data only, to avoid data leakage
vectorizer = TfidfVectorizer()
X_train = vectorizer.fit_transform(train_texts)
X_test = vectorizer.transform(test_texts)

model = MultinomialNB()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print("Train samples:", len(train_texts), " Test samples:", len(test_texts))
print()
print(classification_report(y_test, predictions, zero_division=0))

names = list(complaints)
print("Confusion matrix (rows = actual, columns = predicted)")
print("Order:", names)
print(confusion_matrix(y_test, predictions, labels=names))
