import re

STOPWORDS = [
    "all", "apps", "projects", "having", "show",
    "give", "me", "find", "related", "to", "list",
    "the", "please"
]

def extract_keywords(query):
    query = query.lower()
    query = re.sub(r'[^\w\s]', '', query)

    words = query.split()
    keywords = [w for w in words if w not in STOPWORDS]

    return " ".join(keywords)

def detect_filters(query):
    filters = {}

    q = query.lower()

    if "python" in q:
        filters["AppLanguage"] = "python"

    if "java" in q:
        filters["AppLanguage"] = "java"

    return filters
