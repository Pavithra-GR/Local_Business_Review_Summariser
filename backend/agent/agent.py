
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
import random
from pipeline.data_loader  import get_reviews_by_business, get_reviews_by_city, list_businesses
from pipeline.preprocess   import clean_reviews
from pipeline.sentiment    import analyze_sentiment
from pipeline.summarizer   import (summarize_single, summarize_compare,
                                   summarize_city, summarize_followup)
from pipeline.query_parser import parse_query

# Conversation memory 
_session = {
    "last_business": None,
    "last_reviews":  [],
}

MAX_REVIEWS = 50


def _prepare(reviews: list):
   
    if len(reviews) > MAX_REVIEWS:
        reviews = random.sample(reviews, MAX_REVIEWS)
    cleaned  = clean_reviews(reviews)
    pos, neg = analyze_sentiment(cleaned)
    return pos, neg


def review_pipeline(query: str) -> str:
    
    parsed = parse_query(query)
    mode   = parsed.get("mode", "single")
    bizs   = parsed.get("businesses", [])
    city   = parsed.get("city", "")

    #  FOLLOW-UP 
    if mode == "followup":
        if not _session["last_business"]:
            return " No previous query found. Please search for a business first."
        return summarize_followup(
            question        = query,
            previous_reviews= _session["last_reviews"],
            business_name   = _session["last_business"],
        )

    #  CITY-WIDE SEARCH 
    if mode == "city":
        if not city:
            return " Please specify a city. Example: 'Best chicken in New York'"
        business_reviews = get_reviews_by_city(city)
        if not business_reviews:
            return f" No reviews found for businesses in '{city}'.\nAvailable cities: San Francisco, New York, Brooklyn, Dallas, Houston, Austin, Louisville, Lexington."
        return summarize_city(city, business_reviews)

    #  COMPARE 
    if mode == "compare" and len(bizs) >= 2:
        results = []
        for biz_name in bizs[:2]:
            matched, reviews = get_reviews_by_business(biz_name, city)
            if not matched:
                return f"No reviews found for '{biz_name}'.\nAvailable: {', '.join(list_businesses())}"
            pos, neg = _prepare(reviews)
            results.append((matched, pos, neg))

        biz1, pos1, neg1 = results[0]
        biz2, pos2, neg2 = results[1]
        return summarize_compare(biz1, (pos1, neg1), biz2, (pos2, neg2))

    #  SINGLE BUSINESS 
    biz_name = bizs[0] if bizs else query
    matched, reviews = get_reviews_by_business(biz_name, city)

    if not matched or not reviews:
        suggestions = list_businesses()
        return (
            f" No reviews found for '{biz_name}'.\n\n"
            f"Available businesses:\n" +
            "\n".join(f"  • {b}" for b in suggestions)
        )

    pos, neg = _prepare(reviews)

    # Save to session memory for follow-up questions
    _session["last_business"] = matched
    _session["last_reviews"]  = reviews

    return summarize_single(matched, pos, neg)
