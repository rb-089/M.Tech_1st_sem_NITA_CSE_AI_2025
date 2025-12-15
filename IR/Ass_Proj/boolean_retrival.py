import xml.etree.ElementTree as ET
import re
from collections import defaultdict

file = "Posts.xml"

# ------------------------------
# Build Inverted Index
# ------------------------------
print("Building inverted index...")

inverted_index = defaultdict(set)
qid_to_title = {}

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row" and elem.attrib.get("PostTypeId") == "1":
        qid = elem.attrib.get("Id")
        title = elem.attrib.get("Title", "")
        body = re.sub(r"<.*?>", " ", elem.attrib.get("Body", ""))
        text = (title + " " + body).lower()
        qid_to_title[qid] = title

        # Tokenize
        words = re.findall(r"\b\w+\b", text)
        for word in set(words):  # unique words only
            inverted_index[word].add(qid)
    elem.clear()

print(f"Inverted index built with {len(inverted_index)} unique terms.")

# ------------------------------
# Boolean Query Processor
# ------------------------------
def boolean_query(query, top_n=50):   # ✅ Default = 50 results
    tokens = query.lower().split()
    result_set = set(qid_to_title.keys())  # start with all docs
    current_op = "AND"

    i = 0
    while i < len(tokens):
        token = tokens[i]

        if token in ("and", "or", "not"):
            current_op = token.upper()
        else:
            postings = inverted_index.get(token, set())
            if current_op == "AND":
                result_set = result_set & postings
            elif current_op == "OR":
                result_set = result_set | postings
            elif current_op == "NOT":
                result_set = result_set - postings
        i += 1

    return list(result_set)[:top_n]  # ✅ limit results

# ------------------------------
# Example Queries
# ------------------------------
print("\n=== Step 4: Boolean Retrieval Examples (Top 50) ===")

queries = [
    "windows AND linux",
    "networking OR wifi",
    "ubuntu AND NOT dualboot"
]

for q in queries:
    results = boolean_query(q, top_n=50)  # ✅ fetch top 50
    print(f"\nQuery: {q}")
    print(f"Total Results Retrieved (showing max 50): {len(results)}")
    for qid in results:
        title = qid_to_title.get(qid, "[No Title]")
        print(f"- QID {qid}: {title}")
