import xml.etree.ElementTree as ET
import re
import random

file = "Posts.xml"

# Track answered and unanswered questions
answered_qs = set()
unanswered_qs = []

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
            body = re.sub(r"<.*?>", " ", elem.attrib.get("Body", ""))  # clean HTML

            # Save unanswered questions
            unanswered_qs.append((qid, title, body))

    elem.clear()

# Filter unanswered
unanswered_only = [q for q in unanswered_qs if q[0] not in answered_qs]

print(f"Total Unanswered Questions: {len(unanswered_only)}")

# Pick 5 random unanswered questions
print("\n=== Sample Unanswered Questions ===")
for qid, title, body in random.sample(unanswered_only, 5):
    snippet = body[:200].replace("\n", " ") + ("..." if len(body) > 200 else "")
    print(f"\nQID: {qid}\nTitle: {title}\nBody: {snippet}")
