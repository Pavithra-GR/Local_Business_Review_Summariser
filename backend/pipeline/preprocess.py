
def clean_reviews(reviews: list) -> list:
    """
    Clean a list of review strings.
    - Remove duplicates
    - Remove nulls / placeholder strings
    - Remove reviews shorter than 5 words
    - Strip excess whitespace
    """
    NULL_STRINGS = {"n/a", "none", "null", "na", "-", ""}
    seen    = set()
    cleaned = []

    for r in reviews:
        if not isinstance(r, str):
            continue
        r = r.strip()
        if r.lower() in NULL_STRINGS:
            continue
        if len(r.split()) < 5:          
            continue
        if r in seen:                  
            continue
        seen.add(r)
        cleaned.append(r)

    return cleaned
