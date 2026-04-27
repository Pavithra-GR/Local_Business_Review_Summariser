import os
import pandas as pd
from rapidfuzz import process as fuzz_process, fuzz

DATA_PATH       = os.path.join(os.path.dirname(__file__), "..", "data", "cleaned_yelp_data.csv")
FUZZY_THRESHOLD = 65   

_df = None

def _load():
    global _df
    if _df is None:
        _df = pd.read_csv(DATA_PATH)
        _df.columns = [c.strip() for c in _df.columns]
    return _df


def list_businesses():
   
    df = _load()
    return sorted(df["business"].dropna().unique().tolist())


def _best_match(target, choices, threshold=FUZZY_THRESHOLD):   #Find best matching business name
    
    result = fuzz_process.extractOne(
        target, choices,
        scorer=fuzz.partial_ratio,
        score_cutoff=threshold
    )
    return (result[0], result[1]) if result else (None, 0)  #(matched_name, score) or (None, 0)


def get_reviews_by_business(business_name, city=""):

    df        = _load()
    all_bizs  = df["business"].dropna().unique().tolist()
    matched, _= _best_match(business_name, all_bizs)

    if not matched:
        return None, []

   
    subset = df[df["business"] == matched].copy()

    if city and "city" in df.columns:
        city_sub = subset[subset["city"].str.contains(city, case=False, na=False)].copy()
        if len(city_sub) > 0:
            subset = city_sub

    return matched, subset["review"].dropna().tolist()


def get_reviews_by_city(city):
   
    df = _load()
    if "city" not in df.columns:
        return {}

    subset = df[df["city"].str.contains(city, case=False, na=False)].copy()
    result = {}
    for biz, group in subset.groupby("business"):
        result[biz] = group["review"].dropna().tolist()
    return result
