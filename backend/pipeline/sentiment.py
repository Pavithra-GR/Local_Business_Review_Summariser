
from textblob import TextBlob


def analyze_sentiment(reviews: list, max_each: int = 20):
    """
    Classify reviews into positive and negative using TextBlob polarity.

    Polarity thresholds:
      > 0.1  → positive
      < -0.1 → negative
      else   → neutral (split evenly between buckets for balance)
    """
    positive = []
    negative = []
    neutral  = []

    for review in reviews:
        polarity = TextBlob(review).sentiment.polarity

        if polarity > 0.1:
            positive.append(review)
        elif polarity < -0.1:
            negative.append(review)
        else:
            neutral.append(review)

    mid = len(neutral) // 2
    positive.extend(neutral[:mid])
    negative.extend(neutral[mid:])

    positive = positive[:max_each]
    negative = negative[:max_each]

    return positive, negative
