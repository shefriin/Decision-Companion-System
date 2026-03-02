import re
import pandas as pd

def parse_user_input(user_text,
                     dataset_path="C:/Users/hp/Desktop/data/destinations.csv"):

    text = user_text.lower()
    df = pd.read_csv(dataset_path)

    # -------------------------
    # DOMAIN CHECK
    # -------------------------

    travel_keywords = [
        "travel", "trip", "visit", "destination",
        "tour", "tourism", "adventure", "nightlife",
        "heritage", "nature", "family", "budget",
        "place", "india", "go", "where",
        "holiday", "vacation", "recommend", "best"
    ]

    state_keywords = df["state"].str.lower().unique().tolist()
    destination_keywords = df["destination"].str.lower().unique().tolist()

    domain_detected = False

    # Check travel keywords
    for word in travel_keywords:
        if word in text:
            domain_detected = True
            break

    # Check states
    if not domain_detected:
        for state in state_keywords:
            if state in text:
                domain_detected = True
                break

    # Check destinations
    if not domain_detected:
        for dest in destination_keywords:
            if dest in text:
                domain_detected = True
                break

    if not domain_detected:
        return None
    # -------------------------
    # NORMAL PARSING CONTINUES
    # -------------------------

    weights = {
        "nature_score": 0,
        "heritage_score": 0,
        "nightlife_score": 0,
        "adventure_score": 0,
        "family_friendly_score": 0,
        "budget_score": 0
    }

    mentioned = []

    for dest in destination_keywords:
        if dest in text:
            mentioned.append(dest.title())

    state = None
    for s in state_keywords:
        if s in text:
            state = s.title()

    region = None
    for r in df["region"].str.lower().unique():
        if r in text:
            region = r.title()

    budget_type = None
    budget_value = None

    match = re.search(r'\b(\d{3,5})\b', text)
    if match:
        amount = int(match.group(1))
        if "under" in text:
            budget_type = "max"
            budget_value = amount
        elif "above" in text:
            budget_type = "min"
            budget_value = amount

    # Lower budget intent
    if any(w in text for w in
           ["lower budget", "low budget", "cheap", "affordable", "budget travel"]):
        weights["budget_score"] = 3

    # Higher budget intent
    elif any(w in text for w in
             ["higher budget", "high budget", "luxury", "premium"]):
        weights["budget_score"] = -3

    if "nightlife" in text:
        weights["nightlife_score"] = 3

    if "adventure" in text:
        weights["adventure_score"] = 3

    if sum(weights.values()) == 0:
        weights["nature_score"] = 1

    total = sum(weights.values())
    for key in weights:
        weights[key] /= total

    return weights, mentioned, state, region, budget_type, budget_value
