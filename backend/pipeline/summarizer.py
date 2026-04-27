
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)
MODEL  = "llama-3.1-8b-instant"

#  SINGLE BUSINESS 

def summarize_single(business_name: str, positive_reviews: list, negative_reviews: list) -> str:
    pos_text = "\n".join(f"- {r[:300]}" for r in positive_reviews[:15])
    neg_text = "\n".join(f"- {r[:300]}" for r in negative_reviews[:15])

    prompt = f"""Analyze these reviews for "{business_name}" and return ONLY this exact format:

Pros:
- <specific point from reviews>
- <specific point from reviews>
- <specific point from reviews>
- <specific point from reviews>

Cons:
- <specific point from reviews>
- <specific point from reviews>
- <specific point from reviews>

Summary:
<2-3 sentences about overall experience>

Sentiment:
<exactly one word: Positive, Mixed, or Negative>

Positive Reviews:
{pos_text}

Negative Reviews:
{neg_text}

Rules: Be specific. Reference actual food items and real experiences from the reviews.
No asterisks, no markdown, no extra sections."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=600,
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


#  COMPARE TWO BUSINESSES 

def summarize_compare(biz1: str, reviews1: tuple, biz2: str, reviews2: tuple) -> str:
    """
    reviews1, reviews2 = (positive_list, negative_list) tuples
    """
    def fmt(name, pos, neg):
        p = "\n".join(f"- {r[:200]}" for r in pos[:10])
        n = "\n".join(f"- {r[:200]}" for r in neg[:10])
        return f"=== {name} ===\nPositive:\n{p}\nNegative:\n{n}"

    block = fmt(biz1, reviews1[0], reviews1[1]) + "\n\n" + fmt(biz2, reviews2[0], reviews2[1])

    prompt = f"""Compare these two businesses based on reviews. Return ONLY this format:

--- {biz1} ---
Pros:
- <point>
- <point>
- <point>
Cons:
- <point>
- <point>
Sentiment: <Positive|Mixed|Negative>

--- {biz2} ---
Pros:
- <point>
- <point>
- <point>
Cons:
- <point>
- <point>
Sentiment: <Positive|Mixed|Negative>

Verdict:
<One sentence: which is better overall and for whom>

Reviews:
{block}

No markdown, no asterisks, no extra text."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=800,
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


#  CITY-WIDE SEARCH 

def summarize_city(city: str, business_reviews: dict) -> str:
    """
    business_reviews = {business_name: [reviews]}
    """
    blocks = []
    for biz, reviews in list(business_reviews.items())[:6]:   # top 6 businesses
        sample = reviews[:5]
        text   = "\n".join(f"- {r[:200]}" for r in sample)
        blocks.append(f"=== {biz} ===\n{text}")

    prompt = f"""Based on these reviews for restaurants in {city}, return ONLY this format:

Top Picks in {city}:
1. <Business Name> — <one sentence why>
2. <Business Name> — <one sentence why>
3. <Business Name> — <one sentence why>

Overall City Summary:
<2-3 sentences about the food scene in {city} based on these reviews>

Reviews:
{"".join(blocks)}

No markdown, no asterisks."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500,
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


#  FOLLOW-UP QUESTION 

def summarize_followup(question: str, previous_reviews: list, business_name: str) -> str:
    reviews_text = "\n".join(f"- {r[:300]}" for r in previous_reviews[:20])

    prompt = f"""A user is asking a follow-up question about {business_name}.
Answer based only on the reviews provided. Be concise and specific.

Question: {question}

Reviews:
{reviews_text}

Answer in 2-4 sentences. Reference actual review content."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300,
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()
