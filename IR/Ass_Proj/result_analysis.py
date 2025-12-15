# result_analysis.py

import xml.etree.ElementTree as ET
import re
import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics import precision_score, recall_score, f1_score
from queries import test_queries   # ✅ Import queries from queries.py

file = "Posts.xml"

# ============================
# Load Questions & Build Indexes
# ============================
print("Loading questions and building indexes...")

inverted_index = defaultdict(set)
qid_to_title = {}
docs = []
qid_list = []

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row" and elem.attrib.get("PostTypeId") == "1":
        qid = elem.attrib.get("Id")
        title = elem.attrib.get("Title", "")
        body = re.sub(r"<.*?>", " ", elem.attrib.get("Body", ""))
        text = (title + " " + body).lower()

        qid_to_title[qid] = title

        # Boolean index
        words = re.findall(r"\b\w+\b", text)
        for word in set(words):
            inverted_index[word].add(qid)

        # Ranked index
        if text.strip():
            docs.append(text)
            qid_list.append(qid)
    elem.clear()

print(f"Total questions loaded: {len(qid_to_title)}")

print("Building TF-IDF index...")
vectorizer = TfidfVectorizer(stop_words="english", max_features=50000)
X = vectorizer.fit_transform(docs)

# ============================
# Retrieval Functions
# ============================
def boolean_query(query):
    tokens = query.lower().split()
    result_set = set(qid_to_title.keys())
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
    return list(result_set)

def ranked_query(query, top_n=10):
    query_vec = vectorizer.transform([query.lower()])
    scores = cosine_similarity(query_vec, X).flatten()
    top_indices = scores.argsort()[::-1][:top_n]
    return [qid_list[i] for i in top_indices]

# ============================
# Build Relevance Judgments (Keyword-based)
# ============================
def build_relevance_judgments(queries, top_k=50):
    judgments = {}
    for q in queries:
        q_tokens = set(q.lower().split())
        relevant_qids = set()
        for qid, title in qid_to_title.items():
            text = title.lower()
            if all(token in text for token in q_tokens):
                relevant_qids.add(qid)
            if len(relevant_qids) >= top_k:
                break
        judgments[q] = {"relevant_qids": relevant_qids}
    return judgments

relevance_judgments = build_relevance_judgments(test_queries)

# ============================
# Evaluation Function
# ============================
def evaluate_system(system_name, retrieval_func, queries, top_n=10):
    precisions, recalls, f1s, aps = [], [], [], []
    for q in queries:
        relevant = relevance_judgments[q]["relevant_qids"]
        retrieved = retrieval_func(q)[:top_n]

        y_true = [1 if qid in relevant else 0 for qid in retrieved]
        y_pred = [1] * len(retrieved)

        if sum(y_true) > 0:
            precision = precision_score(y_true, y_pred, zero_division=0)
            recall = recall_score(y_true, y_pred, zero_division=0)
            f1 = f1_score(y_true, y_pred, zero_division=0)
            rels = np.array(y_true)
            cum_precisions = [
                precision_score(rels[:k+1], [1]*(k+1), zero_division=0)
                for k in range(len(rels)) if rels[k] == 1
            ]
            avg_precision = np.mean(cum_precisions) if cum_precisions else 0
        else:
            precision = recall = f1 = avg_precision = 0

        precisions.append(precision)
        recalls.append(recall)
        f1s.append(f1)
        aps.append(avg_precision)

    return {
        "Precision": np.mean(precisions),
        "Recall": np.mean(recalls),
        "F1": np.mean(f1s),
        "MAP": np.mean(aps)
    }

# ============================
# Run Evaluations
# ============================
results_boolean = evaluate_system("Boolean Retrieval", boolean_query, test_queries, top_n=10)
results_ranked = evaluate_system("Ranked Retrieval", ranked_query, test_queries, top_n=10)

print("\n=== Final Results Across 100 Queries ===")
print("Boolean Retrieval:", results_boolean)
print("Ranked Retrieval:", results_ranked)

# ============================
# Visualization
# ============================
metrics = ["Precision", "Recall", "F1", "MAP"]
boolean_scores = [results_boolean[m] for m in metrics]
ranked_scores = [results_ranked[m] for m in metrics]

x = np.arange(len(metrics))
width = 0.35

fig, ax = plt.subplots()
bars1 = ax.bar(x - width/2, boolean_scores, width, label="Boolean")
bars2 = ax.bar(x + width/2, ranked_scores, width, label="Ranked (TF-IDF)")

ax.set_ylabel("Score")
ax.set_title("Evaluation Metrics (100 Queries): Boolean vs Ranked Retrieval")
ax.set_xticks(x)
ax.set_xticklabels(metrics)
ax.legend()

for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height:.2f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha="center", va="bottom")

plt.show()
