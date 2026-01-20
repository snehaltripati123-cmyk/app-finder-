from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import json
from rapidfuzz import fuzz

from processor.nlp import extract_keywords, detect_filters

app = FastAPI()

# Load processed records
with open("output.json") as f:
    records = json.load(f)


def search_logic(query):
    results = []

    q = query.lower()

    for r in records:
        text = r["search_text"]

        score1 = fuzz.ratio(q, text)
        score2 = fuzz.partial_ratio(q, text)

        score = max(score1, score2)

        if score > 40:
            results.append({
                "score": score,
                "data": r["raw_data"]
            })

    results.sort(reverse=True, key=lambda x: x["score"])

    return results[:10]


@app.get("/")
def home():
    with open("index.html") as f:
        return HTMLResponse(content=f.read())


@app.get("/search")
def search(q: str, source: str = None):

    # NLP processing
    keywords = extract_keywords(q)
    filters = detect_filters(q)

    # Run base search
    results = search_logic(keywords)

    # Apply NLP filters
    for k, v in filters.items():
        results = [
            r for r in results
            if v in str(r["data"].get(k, "")).lower()
        ]

    # Optional source filter
    if source:
        results = [
            r for r in results
            if r["data"].get("source_file") == source
        ]

    return results
