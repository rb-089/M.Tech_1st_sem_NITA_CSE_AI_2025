import xml.etree.ElementTree as ET
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

file = "Posts.xml"

# ------------------------------
# Collect Questions
# ------------------------------
print("Collecting questions...")
docs = []
qid_list = []
qid_to_title = {}

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row" and elem.attrib.get("PostTypeId") == "1":
        qid = elem.attrib.get("Id")
        title = elem.attrib.get("Title", "")
        body = re.sub(r"<.*?>", " ", elem.attrib.get("Body", ""))
        text = (title + " " + body).lower()
        if text.strip():
            docs.append(text)
            qid_list.append(qid)
            qid_to_title[qid] = title
    elem.clear()

print(f"Collected {len(docs)} questions.")

# ------------------------------
# Build TF-IDF Matrix
# ------------------------------
print("Building TF-IDF index...")
vectorizer = TfidfVectorizer(stop_words="english", max_features=50000)
X = vectorizer.fit_transform(docs)

# ------------------------------
# Search Function
# ------------------------------
def ranked_query(query, top_n=50):   # ✅ Default changed to 50
    query_vec = vectorizer.transform([query.lower()])
    scores = cosine_similarity(query_vec, X).flatten()
    top_indices = scores.argsort()[::-1][:top_n]
    results = [(qid_list[i], qid_to_title[qid_list[i]], scores[i]) for i in top_indices]
    return results

# ------------------------------
# Example Queries
# ------------------------------
print("\n=== Step 5: Ranked Retrieval Examples (Top 50) ===")

queries = [
    "windows networking",
    "ubuntu dual boot",
    "excel file error"
]

for q in queries:
    results = ranked_query(q, top_n=50)   # ✅ Now fetching 50
    print(f"\nQuery: {q}")
    for qid, title, score in results:
        print(f"- QID {qid} | Score: {score:.4f} | {title}")
