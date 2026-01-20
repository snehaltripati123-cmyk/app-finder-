import re

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"https?://", "", text)
    text = re.sub(r"[^a-z0-9\s./-]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def normalize_row(row, schema):
    tokens = []

    for col, value in row.items():
        if schema[col] in ["text", "url", "category"]:
            cleaned = clean_text(value)
            tokens.append(cleaned)

    return " ".join(tokens)
