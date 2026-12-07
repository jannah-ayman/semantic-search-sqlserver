# Semantic Search with SQL Server 2025

A small demo for our database course on vector databases. It searches a movie dataset in two ways, side by side:

- **Keyword search** with `LIKE`, which only matches the exact words you type.
- **Vector search** with `VECTOR_DISTANCE`, which matches by meaning.

Everything runs locally: SQL Server 2025 Express stores the data and the vectors, and a free embedding model creates them.

## How it works

1. `load_data.py` reads `movies.csv` and turns each movie's text (title + short summary + summary) into a vector of 384 numbers using the model `multi-qa-MiniLM-L6-cos-v1`. The movie and its vector are saved in SQL Server, in a `VECTOR(384)` column.
2. When someone searches, the app turns the query into a vector with the same model.
3. SQL Server returns the movies whose vectors are closest to the query vector, using `VECTOR_DISTANCE('cosine', ...)`.

The loading step only runs once. During the demo, only the query gets embedded, so searches are fast.

## Requirements

- SQL Server 2025 Express (the `VECTOR` type needs 2025)
- SQL Server Management Studio (SSMS)
- ODBC Driver 18 for SQL Server
- Python 3.10 or newer

## Setup

1. Clone the repo and open a terminal in its folder.
2. Install the Python packages:
   ```
   pip install -r requirements.txt
   ```
3. In SSMS, create the database, then run `create_table.sql`:
   ```sql
   CREATE DATABASE VectorDemo;
   ```
4. Open `common.py` and check that `SERVER` matches your SQL Server instance name. The default is `.\SQLEXPRESS` with Windows login. For a SQL login, replace `Trusted_Connection=yes` with `UID=...;PWD=...;` in the connection string.
5. Load the data. This takes a couple of minutes, and the first run downloads the model (about 90 MB):
   ```
   python load_data.py
   ```
6. Start the app:
   ```
   python -m streamlit run app.py
   ```
   It opens at http://localhost:8501.

## Files

| File | Purpose |
|---|---|
| `movies.csv` | The dataset (about 3900 movies) |
| `create_table.sql` | Creates the `Movies` table with a `VECTOR(384)` column |
| `common.py` | Connection string, embedding model, and the embed function |
| `load_data.py` | Embeds the movies and inserts them into SQL Server |
| `search.py` | `vector_search` and `keyword_search` functions |
| `app.py` | Streamlit page that shows both searches side by side |
| `requirements.txt` | Python packages |

## Limitations

- The model only understands English.
- The model reads about the first 256 tokens of each text, so very long summaries are cut off.
- Keyword search here is a basic `LIKE` that counts matching words. SQL Server's Full-Text Search would do better.
- If you change the model or the data, run `load_data.py` again and re-check the queries.

## Troubleshooting

- **"Data source name not found"**: ODBC Driver 18 isn't installed, or the driver name in `common.py` doesn't match.
- **Certificate error on connect**: keep `TrustServerCertificate=yes` in the connection string.
- **Login failed**: wrong instance name in `SERVER`, or the wrong login type.
- **`streamlit` is not recognized**: use `python -m streamlit run app.py`.
- **Error on the `VECTOR` type**: make sure you installed SQL Server 2025, not an older version.
