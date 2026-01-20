import pandas as pd

def load_csv(path):
    try:
        df = pd.read_csv(path)
        df = df.fillna("")
        return df
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return None
