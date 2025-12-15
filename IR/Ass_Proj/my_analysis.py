import xml.etree.ElementTree as ET
import re
import statistics
from collections import defaultdict
from datetime import datetime
import matplotlib.pyplot as plt

file = "Posts.xml"

# ------------------------------
# Data structures
# ------------------------------
tag_counts = defaultdict(int)
unanswered_tag_counts = defaultdict(int)
answers_per_q = defaultdict(int)
answered_qs = set()
time_to_first_answer = []
question_lengths = []
answers_vs_length = []

# ------------------------------
# First pass: collect answers
# ------------------------------
print("Pass 1: Collecting answers...")
for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row" and elem.attrib.get("PostTypeId") == "2":  # Answer
        parent_id = elem.attrib.get("ParentId")
        creation = elem.attrib.get("CreationDate")
        if parent_id:
            answered_qs.add(parent_id)
            answers_per_q[parent_id] += 1
    elem.clear()

# ------------------------------
# Second pass: collect questions
# ------------------------------
print("Pass 2: Collecting questions...")
answers_map = defaultdict(list)  # store answer times

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row" and elem.attrib.get("PostTypeId") == "2":
        parent_id = elem.attrib.get("ParentId")
        creation = elem.attrib.get("CreationDate")
        if parent_id and creation:
            answers_map[parent_id].append(datetime.fromisoformat(creation.replace("Z", "+00:00")))

    elif elem.tag == "row" and elem.attrib.get("PostTypeId") == "1":
        qid = elem.attrib.get("Id")
        title = elem.attrib.get("Title", "")
        body = re.sub(r"<.*?>", " ", elem.attrib.get("Body", ""))
        tags = elem.attrib.get("Tags", "").strip("|").split("|")
        q_creation = elem.attrib.get("CreationDate")

        # Question length
        q_length = len((title + " " + body).split())
        question_lengths.append((qid, q_length))
        if qid in answers_per_q:
            answers_vs_length.append((q_length, answers_per_q[qid]))

        # Tags
        for tag in tags:
            if tag:
                tag_counts[tag] += 1
                if qid not in answered_qs:
                    unanswered_tag_counts[tag] += 1

        # Time to first answer
        if qid in answers_map and q_creation:
            q_time = datetime.fromisoformat(q_creation.replace("Z", "+00:00"))
            first_ans_time = min(answers_map[qid])
            diff_hours = (first_ans_time - q_time).total_seconds() / 3600
            time_to_first_answer.append(diff_hours)

    elem.clear()

# ------------------------------
# 1. Tags with highest % unanswered
# ------------------------------
percent_unanswered = {}
for tag, total in tag_counts.items():
    unanswered = unanswered_tag_counts[tag]
    percent = (unanswered / total) * 100 if total > 0 else 0
    percent_unanswered[tag] = percent

sorted_tags_unanswered = sorted(
    [(tag, percent_unanswered[tag], tag_counts[tag]) for tag in tag_counts if tag_counts[tag] >= 100],
    key=lambda x: x[1],
    reverse=True
)

print("\n=== Tags with Highest % Unanswered ===")
for tag, pct, total in sorted_tags_unanswered[:10]:
    print(f"{tag}: {pct:.2f}% unanswered ({total} total questions)")

# ------------------------------
# 2. Time-to-first-answer distribution
# ------------------------------
if time_to_first_answer:
    avg_time = statistics.mean(time_to_first_answer)
    median_time = statistics.median(time_to_first_answer)
    print("\n=== Time to First Answer ===")
    print(f"Average: {avg_time:.2f} hours")
    print(f"Median: {median_time:.2f} hours")

    plt.figure(figsize=(10,6))
    plt.hist(time_to_first_answer, bins=50, color="lightblue", edgecolor="black")
    plt.xlabel("Hours to First Answer")
    plt.ylabel("Frequency")
    plt.title("Distribution of Time to First Answer")
    plt.xlim(0, 72)  # focus on first 3 days
    plt.tight_layout()
    plt.savefig("time_to_first_answer.png")
    plt.close()

# ------------------------------
# 3. Most common tags in unanswered questions
# ------------------------------
sorted_unanswered_tags = sorted(
    unanswered_tag_counts.items(),
    key=lambda x: x[1],
    reverse=True
)

print("\n=== Most Common Tags in Unanswered Questions ===")
for tag, count in sorted_unanswered_tags[:10]:
    print(f"{tag}: {count} unanswered")

# ------------------------------
# 4. Correlation: Question length vs #answers
# ------------------------------
if answers_vs_length:
    lengths = [x for (x, y) in answers_vs_length]
    answers = [y for (x, y) in answers_vs_length]
    avg_len = statistics.mean(lengths)
    avg_ans = statistics.mean(answers)

    print("\n=== Correlation: Question Length vs #Answers ===")
    print(f"Average Question Length: {avg_len:.2f} words")
    print(f"Average Answers per Question: {avg_ans:.2f}")

    plt.figure(figsize=(8,6))
    plt.scatter(lengths[:5000], answers[:5000], alpha=0.3)  # sample 5000 points for plot
    plt.xlabel("Question Length (words)")
    plt.ylabel("Number of Answers")
    plt.title("Question Length vs Number of Answers")
    plt.tight_layout()
    plt.savefig("length_vs_answers.png")
    plt.close()
