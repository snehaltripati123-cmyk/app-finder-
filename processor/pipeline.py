from processor.loader import load_csv
from processor.schema import detect_column_types
from processor.normalizer import normalize_row


def process_csv(path):
    df = load_csv(path)

    if df is None:
        return None

    schema = detect_column_types(df)

    records = []

    for idx, row in df.iterrows():
        search_text = normalize_row(row, schema)

        record = {
            "id": idx,
            "source_file": path,
            "raw_data": row.to_dict(),
            "search_text": search_text
        }

        records.append(record)

    return records
