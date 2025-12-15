import xml.etree.ElementTree as ET
import re
import random
import statistics

file = "Posts.xml"

# Store questions and comments
questions = {}
comments_map = {}

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row":
        post_type = elem.attrib.get("PostTypeId")
        post_id = elem.attrib.get("Id")

        # Collect questions
        if post_type == "1":
            title = elem.attrib.get("Title", "")
            body = re.sub(r"<.*?>", " ", elem.attrib.get("Body", ""))
            questions[post_id] = (title, body)

        # Collect comments
        if elem.attrib.get("PostId"):
            pid = elem.attrib.get("PostId")
            text = elem.attrib.get("Text", "")
            if pid:
                comments_map.setdefault(pid, []).append(text)

    elem.clear()

# ------------------------------
# Stats on comments
# ------------------------------
comment_counts = [len(comments_map[qid]) for qid in comments_map if qid in questions]

avg_comments = statistics.mean(comment_counts) if comment_counts else 0
max_comments = max(comment_counts) if comment_counts else 0

print("\n=== Step 3.9: Comments Analysis ===")
print(f"Total Questions: {len(questions)}")
print(f"Questions with Comments: {len(comment_counts)}")
print(f"Average Comments per Question: {avg_comments:.2f}")
print(f"Max Comments on a Question: {max_comments}")

# ------------------------------
# Show 5 sample questions with comments
# ------------------------------
questions_with_comments = [qid for qid in questions if qid in comments_map]
sample_qs = random.sample(questions_with_comments, 5)

print("\n=== Sample Questions with Comments ===")
for qid in sample_qs:
    title, body = questions[qid]
    print(f"\nQID {qid}: {title}")
    snippet = body[:200].replace("\n", " ") + ("..." if len(body) > 200 else "")
    print(f"Body: {snippet}")
    print("Comments:")
    for c in comments_map[qid][:5]:  # show first 5 comments
        print(f"- {c}")
