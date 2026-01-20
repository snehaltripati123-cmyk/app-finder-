def detect_column_types(df):
    schema = {}

    for col in df.columns:
        sample = " ".join(df[col].astype(str).head(10))

        col_lower = col.lower()

        if "url" in col_lower or sample.startswith("http"):
            schema[col] = "url"

        elif any(x in col_lower for x in ["lang", "language"]):
            schema[col] = "category"

        elif any(x in col_lower for x in ["id", "ip"]):
            schema[col] = "identifier"

        else:
            schema[col] = "text"

    return schema
