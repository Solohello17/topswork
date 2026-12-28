# Section A: Concept Application

## S1. Two NLP techniques for the chatbot

**Intent classification** finds what the customer wants: track the order, cancel it or complain. Without
it, the bot cannot send the message to the right flow and would have to rely on a few fixed keywords, so
"where is my food" might be missed.

**Named entity recognition (entity extraction)** picks out details such as the order number, food item or
problem ("cold", "late"). Without it, the bot may know the intent but not which order or what went wrong,
so it keeps asking again or takes the wrong action.

## S2. Preprocessing 50,000 reviews

1. Remove missing and duplicate reviews.
2. Convert to lowercase, so "Good" and "good" are the same.
3. Remove or convert emojis, then remove special characters and punctuation. Remove numbers if they are
   not useful.
4. Remove extra spaces and tokenise.
5. Remove stopwords.
6. Stem or lemmatise.

Lowercasing comes before stopword removal because the stopword list is in lowercase. Tokenising comes
before stopword removal and stemming because both work on single words.

Without stopword removal, words like "the" and "is" add many features that carry little meaning. They
increase noise and training time, and in count-based features they can outweigh useful words. Words such
as "not" and "no" should be kept, because removing them turns "not good" into "good". Emojis can also
show sentiment, so for sentiment analysis it is better to convert them to words.

## S3. Bag of Words vs TF-IDF for search

Bag of Words only counts words, so common words like "food" get a high weight. TF-IDF gives more weight
to words that are frequent in one description but rare in others. I would choose **TF-IDF** with cosine
similarity, because words like "spicy" and "chicken" say more than common words.

**Limitation:** it does not understand meaning or word order. "Without onion" may rank a dish containing
onion high, because the word "onion" matches. It also does not know that "hot" can mean "spicy".

## S4. Naive Bayes assumption

Naive Bayes assumes that all features (words) are **independent of each other, given the class**.

In food delivery, "late" and "cold" often appear together, and so do "payment" and "failed". The words
are not independent, so the model counts almost the same evidence twice. Its probabilities become too
confident, and a ticket like "food was cold because it was late" may be put in the wrong class. The
accuracy can still be good if the right class gets the highest score.

## S5. Imbalanced review data

A model that always says "Positive" gets 80% accuracy, so accuracy is misleading. I would use:

- **Recall for each class**, especially Negative, to see how many unhappy customers are found.
- **Macro F1-score**, which balances precision and recall and gives all three classes equal importance.

To handle imbalance I would use **class weights** (`class_weight="balanced"` in Logistic Regression) or
oversample the Negative and Neutral classes. Oversampling must be done on the training data only.

## S6. Attention, and running transformers in production

An RNN reads words one by one and tends to forget earlier words in long text. **Attention** lets every
word look directly at every other word, so long-distance connections are kept. It also allows words to be
processed in parallel during training.

**Challenge:** transformers are slow and need a lot of memory, so several hundred requests per minute can
cause delays and high cost.

**Solution:** use a smaller distilled or quantised model and process requests in small batches. Caching
common replies also helps. Generated replies should be checked before they reach customers.
