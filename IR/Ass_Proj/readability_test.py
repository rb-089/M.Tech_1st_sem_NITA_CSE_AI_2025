import xml.etree.ElementTree as ET
import re
import statistics
import textstat
import matplotlib.pyplot as plt

file = "Posts.xml"

answered_qs = set()
questions = []

# ------------------------------
# Parse XML
# ------------------------------
for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row":
        post_type = elem.attrib.get("PostTypeId")

        if post_type == "2":  # Answer
            parent_id = elem.attrib.get("ParentId")
            if parent_id:
                answered_qs.add(parent_id)

        elif post_type == "1":  # Question
            qid = elem.attrib.get("Id")
            title = elem.attrib.get("Title", "")
            body = re.sub(r"<.*?>", " ", elem.attrib.get("Body", ""))  # remove HTML
            full_text = title + " " + body
            questions.append((qid, full_text))

    elem.clear()

# ------------------------------
# Compute Readability
# ------------------------------
answered_scores = []
unanswered_scores = []

for qid, text in questions:
    score = textstat.flesch_reading_ease(text)
    if qid in answered_qs:
        answered_scores.append(score)
    else:
        unanswered_scores.append(score)

# ------------------------------
# Stats
# ------------------------------
def safe_avg(lst):
    return statistics.mean(lst) if lst else 0

print("\n=== Step 3.7: Readability of Questions ===")
print(f"Answered Questions Avg Readability: {safe_avg(answered_scores):.2f}")
print(f"Unanswered Questions Avg Readability: {safe_avg(unanswered_scores):.2f}")

# ------------------------------
# Visualization
# ------------------------------
plt.figure(figsize=(8,6))

# Boxplot comparison
plt.boxplot(
    [answered_scores, unanswered_scores],
    labels=["Answered", "Unanswered"],
    patch_artist=True,
    boxprops=dict(facecolor="skyblue"),
    medianprops=dict(color="red")
)

plt.title("Readability Comparison: Answered vs Unanswered Questions")
plt.ylabel("Flesch Reading Ease Score")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig("readability_comparison.png", dpi=300)
plt.show()

# Optional: Histogram overlay (uncomment if needed)
plt.figure(figsize=(8,6))
plt.hist(answered_scores, bins=50, alpha=0.6, label="Answered", color="green")
plt.hist(unanswered_scores, bins=50, alpha=0.6, label="Unanswered", color="orange")
plt.axvline(safe_avg(answered_scores), color="green", linestyle="--", label=f"Answered Avg {safe_avg(answered_scores):.2f}")
plt.axvline(safe_avg(unanswered_scores), color="orange", linestyle="--", label=f"Unanswered Avg {safe_avg(unanswered_scores):.2f}")
plt.title("Distribution of Readability Scores")
plt.xlabel("Flesch Reading Ease Score")
plt.ylabel("Number of Questions")
plt.legend()
plt.tight_layout()
plt.savefig("readability_distribution.png", dpi=300)
plt.show()
