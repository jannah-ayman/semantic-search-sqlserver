from search import vector_search, keyword_search

# (query, exact title of the movie you expect to find)
# Add as many as you like. Titles must match the database exactly.
TESTS = [
    ("a criminal who plants an idea in someone's head while they sleep", "Inception"),
    ("explorers leave a dying Earth to look for a new home among the stars", "Interstellar"),
    ("a boy defies his family's rule against music and enters a spirit world", "Coco"),
        ("a timid father crosses the sea to rescue his kidnapped child", "Finding Nemo"),
]


def rank_of(results, title):
    for i, r in enumerate(results, 1):
        if r["title"] == title:
            return i
    return None


print(f"{'Movie':16}{'Vector':>10}{'Keyword':>12}   Query")
print("-" * 90)
for query, title in TESTS:
    v = rank_of(vector_search(query, top_k=500), title)
    k = rank_of(keyword_search(query, top_k=5000), title)
    v_text = str(v) if v else ">500"
    k_text = str(k) if k else "none"
    print(f"{title:16}{v_text:>10}{k_text:>12}   {query}")

# A good demo query has a LOW vector rank (1 to 3) and a HIGH or missing keyword rank.
