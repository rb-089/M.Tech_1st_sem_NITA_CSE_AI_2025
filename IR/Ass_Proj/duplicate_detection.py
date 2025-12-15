import xml.etree.ElementTree as ET
import re
import random
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

file = "Posts.xml"

# -----------------------------
# Collect all questions (titles + bodies)
# -----------------------------
questions = []
for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row" and elem.attrib.get("PostTypeId") == "1":
        qid = elem.attrib.get("Id")
        title = elem.attrib.get("Title", "")
        body = re.sub(r"<.*?>", " ", elem.attrib.get("Body", ""))
        text = (title + " " + body).strip()
        if text:
            questions.append((qid, text))
    elem.clear()

print(f"Collected {len(questions)} total questions.")

# -----------------------------
# Function: Duplicate detection on a chunk
# -----------------------------
def detect_duplicates(sample, threshold=0.7):
    texts = [q[1] for q in sample]
    vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
    X = vectorizer.fit_transform(texts)

    sims = cosine_similarity(X, X)

    duplicates = []
    sim_scores = []
    for i in range(len(sample)):
        for j in range(i + 1, len(sample)):
            sim_scores.append(sims[i, j])
            if sims[i, j] > threshold:
                q1, q2 = sample[i], sample[j]
                duplicates.append((q1[0], q1[1][:80], q2[0], q2[1][:80], sims[i, j]))
    return duplicates, sim_scores

# -----------------------------
# Run multiple batches
# -----------------------------
batch_size = 1000
batches = 3
all_duplicates = []
dup_ratios = []
all_scores = []

for b in range(batches):
    sample = random.sample(questions, batch_size)
    dups, scores = detect_duplicates(sample, threshold=0.7)
    all_duplicates.extend(dups[:5])  # keep a few for examples
    all_scores.extend(scores)

    ratio = (len(dups) / (batch_size * (batch_size - 1) / 2)) * 100
    dup_ratios.append(ratio)

print("\n=== Step 3.8: Duplicate Detection on Full Dataset (Sampled) ===")
print(f"Average Duplicate Rate (estimated): {sum(dup_ratios)/len(dup_ratios):.10f}%")

print("\nSample Duplicates Found:")
for d in all_duplicates[:5]:
    print(f"\nQID {d[0]}: {d[1]}...")
    print(f"QID {d[2]}: {d[3]}...")
    print(f"Similarity: {d[4]:.2f}")

# -----------------------------
# Plot similarity distribution
# -----------------------------
plt.figure(figsize=(8,5))
plt.hist(all_scores, bins=50, color="skyblue", edgecolor="black")
plt.axvline(0.7, color="red", linestyle="--", label="Duplicate Threshold (0.7)")
plt.title("Distribution of Cosine Similarity Scores between Question Pairs")
plt.xlabel("Cosine Similarity")
plt.ylabel("Number of Question Pairs")
plt.legend()
plt.tight_layout()
plt.savefig("duplicate_similarity_distribution.png", dpi=300)
plt.show()
