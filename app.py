import re
import streamlit as st
from search import vector_search, keyword_search

st.set_page_config(page_title="Keyword vs Vector Search", layout="wide")
st.title("Keyword Search vs Vector Search")
st.caption("Same data, same query, two ways of searching. Data: movies stored in SQL Server 2025.")

query = st.text_input("Describe a movie", placeholder="a father searching for his lost son")


def highlight(text, words):
    for w in words:
        text = re.sub(f"({re.escape(w)})", r"**\1**", text, flags=re.IGNORECASE)
    return text


def show(results, score_label, show_matched=False):
    if not results:
        st.warning("No results found.")
        return
    for r in results:
        director = r["director"] or "unknown"
        st.markdown(f"**{r['title']}** ({r['year']}) - Directed by {director}")
        if show_matched:
            st.write(highlight(r["overview"], r["matched"]))
            st.caption(f"Matched words: {', '.join(r['matched'])}")
        else:
            st.write(r["overview"])
            st.caption(f"{score_label}: {r['score']}")
        st.divider()


if query:
    left, right = st.columns(2)
    with left:
        st.subheader("Keyword search (LIKE)")
        show(keyword_search(query), "Matching words", show_matched=True)
    with right:
        st.subheader("Vector search (VECTOR_DISTANCE)")
        show(vector_search(query), "Distance (lower = closer)")