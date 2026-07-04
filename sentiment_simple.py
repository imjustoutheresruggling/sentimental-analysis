#!/usr/bin/env python3
# sentiment_simple.py
# Simple rule-based sentiment classifier (no external dependencies)

import re
from collections import Counter

# Small dummy dataset (review, expected_label - for reference)
DATA = [
    ("Excellent product! Fast shipping and great packaging.", "positive"),
    ("Very happy with the purchase. Works exactly as described.", "positive"),
    ("Five stars — will buy again. Highly recommend.", "positive"),
    ("Amazing quality for the price. Customer service was helpful.", "positive"),
    ("Product arrived early and in perfect condition.", "positive"),
    ("Terrible experience. Item broke after one use.", "negative"),
    ("Wrong item shipped. Customer service is unresponsive.", "negative"),
    ("Poor quality and cheap materials. Do not buy.", "negative"),
    ("Package arrived damaged and the product was scratched.", "negative"),
    ("Product is okay — does the job but nothing special.", "neutral"),
    ("Average quality, shipment took a bit longer than expected.", "neutral"),
    ("Works fine but setup instructions could be clearer.", "neutral"),
]

POSITIVE = {
    "excellent", "great", "happy", "love", "amazing", "perfect", "good",
    "fast", "superb", "recommend", "five", "helpful", "comfortable", "best",
    "fantastic", "nice", "worth"
}
NEGATIVE = {
    "terrible", "broke", "wrong", "unresponsive", "poor", "damaged",
    "disappointed", "stopped", "overpriced", "late", "missing",
    "cheap", "do not buy", "avoid", "bad", "scratch", "scratched", "refund"
}


def normalize(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s']", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def classify(text):
    text_n = normalize(text)
    # catch common negative phrases
    if any(phrase in text_n for phrase in ("do not buy", "do not recommend", "never again")):
        return "negative"
    score = 0
    for w in text_n.split():
        if w in POSITIVE:
            score += 1
        if w in NEGATIVE:
            score -= 1
    if score > 0:
        return "positive"
    if score < 0:
        return "negative"
    return "neutral"


def main():
    print("Simple sentiment classifier — keyword scoring\n")
    results = []
    for review, expected in DATA:
        pred = classify(review)
        results.append(pred)
        print(f"Review: {review}")
        print(f" Predicted: {pred}    (expected: {expected})\n")

    counts = Counter(results)
    print("Summary of predictions:", dict(counts))

    # New example reviews
    examples = [
        "Absolutely love it! The quality is fantastic and shipping was quick.",
        "I'm disappointed. The product stopped working after two days.",
        "It is okay — nothing special, but it arrives as described.",
        "Color was different than the picture and the box was dented."
    ]
    print("\nNew examples:")
    for ex in examples:
        print(f" - \"{ex}\" => {classify(ex)}")


if __name__ == "__main__":
    main()
