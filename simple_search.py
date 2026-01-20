import json
from rapidfuzz import fuzz

with open("output.json") as f:
    records = json.load(f)


def search(query):
    results = []

    for r in records:
        score = fuzz.token_set_ratio(query.lower(), r["search_text"])

        if score > 50:
            results.append({
                "score": score,
                "data": r["raw_data"],
                "source": r["source_file"]
            })

    results.sort(reverse=True, key=lambda x: x["score"])

    return results[:10]


while True:
    q = input("Search: ")
    res = search(q)

    for score, item in res:
        print(score, "->", item["raw_data"])
