import json
import pandas as pd
from common import get_connection, model

CSV_FILE = "movies.csv"          # change to your file name
EMBED_COLUMN = "Summary"   # later, try "Summary" and compare the results

df = pd.read_csv(CSV_FILE)
df = df.dropna(subset=["Title", "Summary"])
df = df[df["Summary"].str.len() > 300].reset_index(drop=True)
print(f"Loading {len(df)} movies...")

# Same text format for every row: title + summary
# (if the chosen column is empty for a row, fall back to the short summary)
texts = (df["Title"] + ". " + df["Short Summary"].fillna("") + " " + df["Summary"]).tolist()

embeddings = model.encode(texts, show_progress_bar=True)

# Replace NaN with None so SQL Server gets NULL
df = df.astype(object).where(df.notna(), None)


def clean_year(v):
    try:
        return str(int(float(v)))
    except (TypeError, ValueError):
        return None


def to_float(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


conn = get_connection()
cur = conn.cursor()
cur.execute("DELETE FROM Movies")  # so you can re-run the script safely

sql = """
INSERT INTO Movies (Title, ReleasedYear, Rating, Director, ShortSummary, Summary, Embedding)
VALUES (?, ?, ?, ?, ?, ?, CAST(CAST(? AS NVARCHAR(MAX)) AS VECTOR(384)))
"""

for i, row in df.iterrows():
    cur.execute(
        sql,
        row["Title"],
        clean_year(row["Year"]),
        to_float(row["Rating"]),
        row["Director"],
        row["Short Summary"],
        row["Summary"],
        json.dumps(embeddings[i].tolist()),
    )

conn.commit()
conn.close()
print("Done.")