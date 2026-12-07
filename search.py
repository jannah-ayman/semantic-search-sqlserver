from common import get_connection, embed


def vector_search(query, top_k=5):
    """Search by meaning: embed the query, then find the closest vectors in SQL Server."""
    sql = """
    SELECT TOP (?) Title, ReleasedYear, Director, Summary,
           VECTOR_DISTANCE('cosine', Embedding, CAST(CAST(? AS NVARCHAR(MAX)) AS VECTOR(384))) AS Distance
    FROM Movies
    ORDER BY Distance
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql, top_k, embed(query))
    rows = cur.fetchall()
    conn.close()
    return [
        {"title": r[0], "year": r[1], "director": r[2], "overview": r[3], "score": round(r[4], 3)}
        for r in rows
    ]


def keyword_search(query, top_k=5):
    """Normal search with LIKE: finds rows containing the exact words typed."""
    words = [w for w in query.lower().split() if len(w) > 3]  # skip short words like "a", "the"
    if not words:
        return []

    conditions = " OR ".join(["Title LIKE ? OR Summary LIKE ?"] * len(words))
    params = [f"%{w}%" for w in words for _ in range(2)]
    sql = f"SELECT Title, ReleasedYear, Director, Summary FROM Movies WHERE {conditions}"

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql, params)
    rows = cur.fetchall()
    conn.close()

    results = []
    for r in rows:
        text = (r[0] + " " + (r[3] or "")).lower()
        matched = [w for w in words if w in text]
        results.append(
            {"title": r[0], "year": r[1], "director": r[2], "overview": r[3] or "",
             "score": len(matched), "matched": matched}
        )
    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:top_k]